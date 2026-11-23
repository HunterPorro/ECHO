// Save loader — implementation.

#include "EchoSaveLoader.h"
#include "EchoQuestData.h"
#include "EchoSaveGame.h"
#include "EchoScripShopData.h"
#include "EchoSha256.h"
#include "EchoTimelineTypes.h"
#include "Dom/JsonObject.h"
#include "HAL/FileManager.h"
#include "Misc/FileHelper.h"
#include "Serialization/JsonReader.h"
#include "Serialization/JsonSerializer.h"
#include "Serialization/JsonWriter.h"

namespace
{
	// -- JSON read helpers -------------------------------------------------
	// Every getter below is tolerant: a missing or wrongly-typed
	// field returns the default instead of crashing, exactly like
	// game_state.from_dict. The caller decides whether a missing
	// field is an error (only the version is).

	bool GetStringArray(const TSharedPtr<FJsonObject>& JsonObject, const FString& FieldName, TArray<FString>& OutValues)
	{
		const TArray<TSharedPtr<FJsonValue>>* Array = nullptr;
		if (!JsonObject->TryGetArrayField(FieldName, Array) || !Array)
		{
			return false;
		}
		for (const TSharedPtr<FJsonValue>& Value : *Array)
		{
			FString Item;
			if (Value.IsValid() && Value->TryGetString(Item))
			{
				OutValues.Add(Item);
			}
		}
		return true;
	}

	bool GetStringMap(const TSharedPtr<FJsonObject>& JsonObject, const FString& FieldName, TMap<FString, FString>& OutMap)
	{
		const TSharedPtr<FJsonObject>* Object = nullptr;
		if (!JsonObject->TryGetObjectField(FieldName, Object) || !Object || !(*Object).IsValid())
		{
			return false;
		}
		for (const TPair<FString, TSharedPtr<FJsonValue>>& Pair : (*Object)->Values)
		{
			FString Item;
			if (Pair.Value.IsValid() && Pair.Value->TryGetString(Item))
			{
				OutMap.Add(Pair.Key, Item);
			}
		}
		return true;
	}

	bool GetIntMap(const TSharedPtr<FJsonObject>& JsonObject, const FString& FieldName, TMap<FString, int32>& OutMap)
	{
		const TSharedPtr<FJsonObject>* Object = nullptr;
		if (!JsonObject->TryGetObjectField(FieldName, Object) || !Object || !(*Object).IsValid())
		{
			return false;
		}
		for (const TPair<FString, TSharedPtr<FJsonValue>>& Pair : (*Object)->Values)
		{
			double Number = 0.0;
			if (Pair.Value.IsValid() && Pair.Value->TryGetNumber(Number))
			{
				OutMap.Add(Pair.Key, FMath::Max(0, FMath::RoundToInt(Number)));
			}
		}
		return true;
	}

	// -- JSON write helpers ------------------------------------------------

	TSharedPtr<FJsonValue> MakeStringValue(const FString& Value)
	{
		return MakeShareable(new FJsonValueString(Value));
	}

	TSharedPtr<FJsonValue> MakeNumberValue(double Value)
	{
		return MakeShareable(new FJsonValueNumber(Value));
	}

	TSharedPtr<FJsonValue> MakeBoolValue(bool Value)
	{
		return MakeShareable(new FJsonValueBoolean(Value));
	}

	TArray<TSharedPtr<FJsonValue>> NameArray(const TSet<FName>& Names)
	{
		TArray<FName> Sorted = Names.Array();
		Sorted.Sort([](const FName& A, const FName& B) { return A.ToString() < B.ToString(); });
		TArray<TSharedPtr<FJsonValue>> Out;
		for (const FName& Name : Sorted)
		{
			Out.Add(MakeStringValue(Name.ToString()));
		}
		return Out;
	}

	TSharedPtr<FJsonObject> NameIntMap(const TMap<FName, int32>& Map)
	{
		TSharedRef<FJsonObject> Out = MakeShareable(new FJsonObject());
		TArray<FName> Keys;
		Map.GetKeys(Keys);
		Keys.Sort([](const FName& A, const FName& B) { return A.ToString() < B.ToString(); });
		for (const FName& Key : Keys)
		{
			const int32* Value = Map.Find(Key);
			Out->SetNumberField(Key.ToString(), Value ? *Value : 0);
		}
		return Out;
	}

	// -- Python-format JSON (code sprint 13, ECHO-CODE-13) --------------
	// The Python save file is written by game_state.py save():
	// json.dump(to_dict(), fh, indent=2, sort_keys=True), and the
	// checksum is _save_checksum(payload) = SHA-256 over
	// json.dumps(payload, sort_keys=True, separators=(",", ":")).
	// FJsonSerializer cannot produce either form: it writes keys
	// in hash order (not sorted), and its float formatting is not
	// Python's repr. So the writer below serializes by hand, in
	// both forms, following the Python rules exactly. The Python
	// mirror in save_convert.py (cpp_canonical_json /
	// cpp_pretty_json / validate_cpp_writer_mirror) implements the
	// same rules and checks them byte-for-byte against
	// json.dumps — that is the offline proof the spec is right.
	// The C++ itself is uncompiled here; the first thing to check
	// on Hunter's laptop is the hash of a written file against
	// the Python side (see Docs/cpp-pause-savewriter.md).

	// Object fields whose VALUES are all integers in the Python
	// save (code sprint 43, ECHO-CODE-43): scrip_purchases
	// (item id -> times bought). FJsonValueNumber stores doubles,
	// so the serializers take this set and write a nested
	// object's numbers with FString::FromInt when its field name
	// is in it — the same rule as PythonIntFields at the root
	// (defined below). Without it the counts would canonicalize
	// as "2.0" while Python's json.dumps writes the int 2, and
	// the checksum would fail on a file this writer wrote.
	const TSet<FString> PythonIntObjectFields = {TEXT("scrip_purchases")};

	// Escape one string the way Python's json.dumps with
	// ensure_ascii=True does: " and \ are backslash-escaped, the
	// five short control escapes (\b \f \n \r \t), other control
	// chars as \u00XX, and DEL (0x7F) plus every non-ASCII code
	// point as \uXXXX (surrogate pairs above U+FFFF). / is NOT
	// escaped. (The first draft of this comment said DEL was not
	// escaped — wrong: CPython's ASCII escape regex is [^\ -~],
	// so 0x7F becomes \u007f. The Python mirror in
	// save_convert.py caught it before commit.) The FString is
	// decoded from UTF-8 first, so the code points are right
	// whatever TCHAR is.
	FString EscapePythonString(const FString& Value)
	{
		const FTCHARToUTF8 Utf8(*Value);
		const uint8* Bytes = reinterpret_cast<const uint8*>(Utf8.Get());
		const int32 Length = Utf8.Length();
		FString Out;
		Out += TEXT("\"");
		int32 i = 0;
		while (i < Length)
		{
			const uint8 First = Bytes[i];
			uint32 CodePoint = 0;
			int32 Extra = 0;
			if (First < 0x80)
			{
				CodePoint = First;
			}
			else if ((First & 0xE0) == 0xC0)
			{
				CodePoint = First & 0x1F;
				Extra = 1;
			}
			else if ((First & 0xF0) == 0xE0)
			{
				CodePoint = First & 0x0F;
				Extra = 2;
			}
			else if ((First & 0xF8) == 0xF0)
			{
				CodePoint = First & 0x07;
				Extra = 3;
			}
			else
			{
				// An invalid lead byte (cannot happen — the input
				// is valid UTF-8 from FTCHARToUTF8): emit it
				// escaped and move on, never crash.
				Out += FString::Printf(TEXT("\\u%04x"), First);
				++i;
				continue;
			}
			bool bValid = true;
			for (int32 j = 1; j <= Extra; ++j)
			{
				if (i + j >= Length || (Bytes[i + j] & 0xC0) != 0x80)
				{
					bValid = false;
					break;
				}
				CodePoint = (CodePoint << 6) | (Bytes[i + j] & 0x3F);
			}
			if (!bValid)
			{
				Out += FString::Printf(TEXT("\\u%04x"), First);
				++i;
				continue;
			}
			i += Extra + 1;

			switch (CodePoint)
			{
			case '"': Out += TEXT("\\\""); break;
			case '\\': Out += TEXT("\\\\"); break;
			case '\b': Out += TEXT("\\b"); break;
			case '\f': Out += TEXT("\\f"); break;
			case '\n': Out += TEXT("\\n"); break;
			case '\r': Out += TEXT("\\r"); break;
			case '\t': Out += TEXT("\\t"); break;
			default:
				if (CodePoint < 0x20 || CodePoint >= 0x7F)
				{
					if (CodePoint > 0xFFFF)
					{
						// Surrogate pair, like Python's \uXXXX\uXXXX.
						const uint32 V = CodePoint - 0x10000;
						Out += FString::Printf(TEXT("\\u%04x\\u%04x"),
							0xD800 + (V >> 10), 0xDC00 + (V & 0x3FF));
					}
					else
					{
						Out += FString::Printf(TEXT("\\u%04x"), CodePoint);
					}
				}
				else
				{
					Out.AppendChar(static_cast<TCHAR>(CodePoint));
				}
				break;
			}
		}
		Out += TEXT("\"");
		return Out;
	}

	// Format a double the way Python's repr(float) does: the
	// shortest digit string that round-trips, in fixed notation
	// when the decimal exponent is -4..15 and scientific notation
	// otherwise ("1e+16", "1.5e-07" — exponent always signed,
	// at least two digits). %g alone is NOT enough: it switches
	// to scientific at 10^precision, so 1000000.0 would come out
	// as "1e+06" where Python writes "1000000.0". The digits come
	// from %.*e at precisions 1..17 (first precision that
	// round-trips wins); the layout is Python's, not %g's.
	// Returns an empty string for a non-finite value — the caller
	// refuses the save then (Python's json.dumps would write
	// Infinity/NaN, which is not valid JSON).
	FString FormatPythonFloat(double Value)
	{
		if (!FMath::IsFinite(Value))
		{
			return FString();
		}
		if (Value == 0.0)
		{
			// -0.0 keeps its sign in Python.
			return (1.0 / Value < 0.0) ? FString(TEXT("-0.0")) : FString(TEXT("0.0"));
		}
		const bool bNegative = Value < 0.0;
		const double AbsValue = bNegative ? -Value : Value;

		// Shortest digits that round-trip: %.*e gives one digit
		// before the point and the rest after it.
		FString Digits;
		int32 Exponent = 0;
		bool bFound = false;
		for (int32 Precision = 1; Precision <= 17 && !bFound; ++Precision)
		{
			char Buffer[64];
			FCStringAnsi::Snprintf(Buffer, sizeof(Buffer), "%.*e", Precision - 1, AbsValue);
			if (FCStringAnsi::Atof(Buffer) != AbsValue)
			{
				continue;
			}
			// Buffer is "d[.ddd]e±XX": take the digits and the
			// exponent out of it.
			int32 EPos = -1;
			for (int32 i = 0; Buffer[i] != '\0'; ++i)
			{
				if (Buffer[i] == 'e' || Buffer[i] == 'E')
				{
					EPos = i;
					break;
				}
			}
			if (EPos < 0)
			{
				continue;
			}
			Digits = FString(1, static_cast<ANSICHAR>(Buffer[0]));
			if (Buffer[1] == '.')
			{
				for (int32 i = 2; i < EPos; ++i)
				{
					Digits += FString(1, static_cast<ANSICHAR>(Buffer[i]));
				}
			}
			Exponent = FCStringAnsi::Atoi(Buffer + EPos + 1);
			bFound = true;
		}
		if (!bFound)
		{
			// Unreachable in practice (17 significant digits
			// always round-trip a double); fall back to %.17g
			// rather than writing nothing.
			char Buffer[64];
			FCStringAnsi::Snprintf(Buffer, sizeof(Buffer), "%.17g", AbsValue);
			FString Out(Buffer);
			if (!Out.Contains(TEXT(".")) && !Out.Contains(TEXT("e")) && !Out.Contains(TEXT("E")))
			{
				Out += TEXT(".0");
			}
			return bNegative ? FString(TEXT("-")) + Out : Out;
		}

		// Python's layout. Value = 0.Digits * 10^(Exponent+1).
		FString Out;
		if (bNegative)
		{
			Out += TEXT("-");
		}
		if (Exponent >= -4 && Exponent < 16)
		{
			if (Exponent >= 0)
			{
				// Fixed: integer part is the first Exponent+1
				// digits, fraction is the rest.
				const int32 IntLen = Exponent + 1;
				if (Digits.Len() <= IntLen)
				{
					Out += Digits;
					for (int32 i = Digits.Len(); i < IntLen; ++i)
					{
						Out += TEXT("0");
					}
					Out += TEXT(".0");
				}
				else
				{
					Out += Digits.Left(IntLen);
					Out += TEXT(".");
					Out += Digits.Mid(IntLen);
				}
			}
			else
			{
				// Fixed, below one: "0." + zeros + digits.
				Out += TEXT("0.");
				for (int32 i = 0; i < -Exponent - 1; ++i)
				{
					Out += TEXT("0");
				}
				Out += Digits;
			}
		}
		else
		{
			// Scientific: one digit, optional fraction, "e",
			// sign, at least two exponent digits.
			Out += Digits.Left(1);
			if (Digits.Len() > 1)
			{
				Out += TEXT(".");
				Out += Digits.Mid(1);
			}
			Out += TEXT("e");
			Out += Exponent >= 0 ? TEXT("+") : TEXT("-");
			const int32 AbsExponent = FMath::Abs(Exponent);
			if (AbsExponent < 10)
			{
				Out += TEXT("0");
			}
			Out += FString::FromInt(AbsExponent);
		}
		return Out;
	}

	// -- Canonical / pretty JSON over an FJsonObject tree -------------
	// Both forms sort keys (Python sort_keys=True) and escape
	// strings the same way. The canonical form is compact with
	// no whitespace (Python separators=(",", ":")); the pretty
	// form is Python's json.dump(indent=2): 2 spaces per level,
	// ": " after keys, ",\n" between items, empty containers as
	// [] / {}. RootIntFields are the top-level fields that are
	// integers in the Python save (save_version, ngplus_cycles):
	// an FJsonValueNumber stores a double, so without this list
	// "6" would come out as "6.0" and fail validate_save_dict
	// ("save_version is not an integer").

	void AppendCanonicalValue(FString& Out, const TSharedPtr<FJsonValue>& Value);
	void AppendPrettyValue(FString& Out, const TSharedPtr<FJsonValue>& Value, int32 Indent);

	void AppendCanonicalObject(FString& Out, const TSharedPtr<FJsonObject>& Object,
		const TSet<FString>& RootIntFields, bool bIsRoot, bool bIntValues = false)
	{
		if (!Object.IsValid())
		{
			Out += TEXT("null");
			return;
		}
		TArray<FString> Keys;
		Object->Values.GetKeys(Keys);
		Keys.Sort();
		Out += TEXT("{");
		bool bFirst = true;
		for (const FString& Key : Keys)
		{
			if (!bFirst)
			{
				Out += TEXT(",");
			}
			bFirst = false;
			Out += EscapePythonString(Key);
			Out += TEXT(":");
			const TSharedPtr<FJsonValue>* Found = Object->Values.Find(Key);
			const TSharedPtr<FJsonValue>& Value = Found ? *Found : nullptr;
			if (((bIsRoot && RootIntFields.Contains(Key)) || bIntValues)
				&& Value.IsValid() && Value->Type == EJson::Number)
			{
				// An integer field (save_version / ngplus_cycles
				// at the root, or any value of an int-object like
				// scrip_purchases): written bare, "2", not "2.0"
				// — Python's json.dumps writes an int that way,
				// and the checksum covers this form.
				double Number = 0.0;
				Value->TryGetNumber(Number);
				Out += FString::FromInt(FMath::RoundToInt(Number));
			}
			else if (Value.IsValid() && Value->Type == EJson::Object
				&& PythonIntObjectFields.Contains(Key))
			{
				// A nested object whose values are all integers
				// (scrip_purchases): recurse with bIntValues, so
				// its counts canonicalize as bare integers.
				const TSharedPtr<FJsonObject>* ChildObject = nullptr;
				Value->TryGetObject(ChildObject);
				AppendCanonicalObject(Out, ChildObject ? *ChildObject : nullptr, TSet<FString>(), false, true);
			}
			else
			{
				AppendCanonicalValue(Out, Value);
			}
		}
		Out += TEXT("}");
	}

	void AppendCanonicalValue(FString& Out, const TSharedPtr<FJsonValue>& Value)
	{
		if (!Value.IsValid())
		{
			Out += TEXT("null");
			return;
		}
		switch (Value->Type)
		{
		case EJson::Null:
			Out += TEXT("null");
			break;
		case EJson::String:
		{
			FString StringValue;
			Value->TryGetString(StringValue);
			Out += EscapePythonString(StringValue);
			break;
		}
		case EJson::Number:
		{
			double Number = 0.0;
			Value->TryGetNumber(Number);
			Out += FormatPythonFloat(Number);
			break;
		}
		case EJson::Boolean:
		{
			bool bBool = false;
			Value->TryGetBool(bBool);
			Out += bBool ? TEXT("true") : TEXT("false");
			break;
		}
		case EJson::Array:
		{
			const TArray<TSharedPtr<FJsonValue>>* Array = nullptr;
			Value->TryGetArray(Array);
			Out += TEXT("[");
			if (Array)
			{
				bool bFirst = true;
				for (const TSharedPtr<FJsonValue>& Item : *Array)
				{
					if (!bFirst)
					{
						Out += TEXT(",");
					}
					bFirst = false;
					AppendCanonicalValue(Out, Item);
				}
			}
			Out += TEXT("]");
			break;
		}
		case EJson::Object:
		{
			const TSharedPtr<FJsonObject>* Object = nullptr;
			Value->TryGetObject(Object);
			// Nested objects reached here are NOT int-objects:
			// the int-object rule (scrip_purchases) is decided
			// by field name in AppendCanonicalObject, which
			// recurses with bIntValues instead of coming
			// through here. The remaining nested objects have
			// no integer values (choices are strings, dialogue
			// entries are strings + a bool).
			AppendCanonicalObject(Out, Object ? *Object : nullptr, TSet<FString>(), false);
			break;
		}
		default:
			Out += TEXT("null");
			break;
		}
	}

	void AppendPrettyObject(FString& Out, const TSharedPtr<FJsonObject>& Object,
		const TSet<FString>& RootIntFields, bool bIsRoot, int32 Indent, bool bIntValues = false)
	{
		if (!Object.IsValid() || Object->Values.Num() == 0)
		{
			Out += TEXT("{}");
			return;
		}
		TArray<FString> Keys;
		Object->Values.GetKeys(Keys);
		Keys.Sort();
		const FString Pad = FString::ChrN(Indent, TEXT(' '));
		const FString ChildPad = FString::ChrN(Indent + 2, TEXT(' '));
		Out += TEXT("{\n");
		bool bFirst = true;
		for (const FString& Key : Keys)
		{
			if (!bFirst)
			{
				Out += TEXT(",\n");
			}
			bFirst = false;
			Out += ChildPad;
			Out += EscapePythonString(Key);
			Out += TEXT(": ");
			const TSharedPtr<FJsonValue>* Found = Object->Values.Find(Key);
			const TSharedPtr<FJsonValue>& Value = Found ? *Found : nullptr;
			if (((bIsRoot && RootIntFields.Contains(Key)) || bIntValues)
				&& Value.IsValid() && Value->Type == EJson::Number)
			{
				// An integer field (save_version / ngplus_cycles
				// at the root, or any value of an int-object like
				// scrip_purchases): written bare, "2", not "2.0"
				// — Python's json.dump writes an int that way.
				double Number = 0.0;
				Value->TryGetNumber(Number);
				Out += FString::FromInt(FMath::RoundToInt(Number));
			}
			else if (Value.IsValid() && Value->Type == EJson::Object
				&& PythonIntObjectFields.Contains(Key))
			{
				// A nested object whose values are all integers
				// (scrip_purchases): recurse with bIntValues, so
				// its counts print as bare integers.
				const TSharedPtr<FJsonObject>* ChildObject = nullptr;
				Value->TryGetObject(ChildObject);
				AppendPrettyObject(Out, ChildObject ? *ChildObject : nullptr, TSet<FString>(), false, Indent, true);
			}
			else
			{
				AppendPrettyValue(Out, Value, Indent + 2);
			}
		}
		Out += TEXT("\n");
		Out += Pad;
		Out += TEXT("}");
	}

	void AppendPrettyValue(FString& Out, const TSharedPtr<FJsonValue>& Value, int32 Indent)
	{
		if (!Value.IsValid())
		{
			Out += TEXT("null");
			return;
		}
		switch (Value->Type)
		{
		case EJson::Null:
			Out += TEXT("null");
			break;
		case EJson::String:
		{
			FString StringValue;
			Value->TryGetString(StringValue);
			Out += EscapePythonString(StringValue);
			break;
		}
		case EJson::Number:
		{
			double Number = 0.0;
			Value->TryGetNumber(Number);
			Out += FormatPythonFloat(Number);
			break;
		}
		case EJson::Boolean:
		{
			bool bBool = false;
			Value->TryGetBool(bBool);
			Out += bBool ? TEXT("true") : TEXT("false");
			break;
		}
		case EJson::Array:
		{
			const TArray<TSharedPtr<FJsonValue>>* Array = nullptr;
			Value->TryGetArray(Array);
			if (!Array || Array->Num() == 0)
			{
				Out += TEXT("[]");
				break;
			}
			const FString Pad = FString::ChrN(Indent, TEXT(' '));
			const FString ChildPad = FString::ChrN(Indent + 2, TEXT(' '));
			Out += TEXT("[\n");
			bool bFirst = true;
			for (const TSharedPtr<FJsonValue>& Item : *Array)
			{
				if (!bFirst)
				{
					Out += TEXT(",\n");
				}
				bFirst = false;
				Out += ChildPad;
				AppendPrettyValue(Out, Item, Indent + 2);
			}
			Out += TEXT("\n");
			Out += Pad;
			Out += TEXT("]");
			break;
		}
		case EJson::Object:
		{
			const TSharedPtr<FJsonObject>* Object = nullptr;
			Value->TryGetObject(Object);
			AppendPrettyObject(Out, Object ? *Object : nullptr, TSet<FString>(), false, Indent);
			break;
		}
		default:
			Out += TEXT("null");
			break;
		}
	}

	// The top-level fields that are integers in the Python save.
	// (Only save_version and ngplus_cycles: every other number
	// at the root is a float. The nested integer values live in
	// int-objects — see PythonIntObjectFields above, code sprint
	// 43 — not here.)
	const TSet<FString> PythonIntFields = {TEXT("save_version"), TEXT("ngplus_cycles")};

	// The Python slot label (game_state.py slot_label_for_dict):
	// "Chapter 12 — S3 — 6h 12m". NOT the C++ BuildSlotLabel
	// ("Ch. 12 — ..."): each format recomputes its own label
	// (save_convert.py, same rule).
	FString PythonSlotLabel(const UEchoSaveGame* Save)
	{
		const int32 TotalSeconds = FMath::Max(0, FMath::RoundToInt(Save->PlaytimeSeconds));
		const int32 Hours = TotalSeconds / 3600;
		const int32 Minutes = (TotalSeconds % 3600) / 60;
		return FString::Printf(TEXT("Chapter %s — %s — %dh %02dm"),
			*Save->CurrentChapter.ToString(),
			*FEchoTimelineData::StateToString(Save->TimelineState),
			Hours, Minutes);
	}

	// Build the Python payload (game_state.py to_dict): the Python
	// keys only — no slot_name, none of the four derived fields
	// (ending_lenses_earned, trial_progress, anchor_progress,
	// scrip: the Python directors re-derive them on demand, see
	// save_convert.py ue_to_python). scrip_purchases IS in here
	// (code sprint 43, ECHO-CODE-43): it is a stored field, not
	// derived — game_state.py to_dict writes it, and the balance
	// (scrip) is derived from it on the Python side. The checksum
	// is NOT in here yet — it is computed over the canonical form
	// of this object and added by WritePythonSave.
	TSharedRef<FJsonObject> BuildPythonSaveObject(const UEchoSaveGame* Save)
	{
		TSharedRef<FJsonObject> Payload = MakeShareable(new FJsonObject());
		Payload->SetNumberField(TEXT("save_version"), Save->SaveFileVersion);
		Payload->SetStringField(TEXT("chapter"), Save->CurrentChapter.ToString());
		Payload->SetStringField(TEXT("timeline_sid"), FEchoTimelineData::StateToString(Save->TimelineState));
		Payload->SetArrayField(TEXT("completed_beats"), NameArray(Save->CompletedBeats));

		TSharedRef<FJsonObject> ChoicesObject = MakeShareable(new FJsonObject());
		TArray<FName> ChoiceKeys;
		Save->Choices.GetKeys(ChoiceKeys);
		ChoiceKeys.Sort([](const FName& A, const FName& B) { return A.ToString() < B.ToString(); });
		for (const FName& Key : ChoiceKeys)
		{
			const FName* Tag = Save->Choices.Find(Key);
			ChoicesObject->SetStringField(Key.ToString(), Tag ? Tag->ToString() : TEXT(""));
		}
		Payload->SetObjectField(TEXT("choices"), ChoicesObject);

		Payload->SetArrayField(TEXT("quests_done"), NameArray(Save->QuestsDone));

		TArray<TSharedPtr<FJsonValue>> ErasedArray;
		for (const FEchoErasedEntry& Entry : Save->ErasedLog)
		{
			TArray<TSharedPtr<FJsonValue>> Triple;
			Triple.Add(MakeStringValue(Entry.QuestId.ToString()));
			Triple.Add(MakeStringValue(FEchoTimelineData::StateToString(Entry.FromState)));
			Triple.Add(MakeStringValue(FEchoTimelineData::StateToString(Entry.ToState)));
			ErasedArray.Add(MakeShareable(new FJsonValueArray(Triple)));
		}
		Payload->SetArrayField(TEXT("erased_log"), ErasedArray);

		Payload->SetArrayField(TEXT("flags"), NameArray(Save->Flags));
		Payload->SetNumberField(TEXT("headache"), Save->Headache);
		// to_dict rounds playtime to 1 decimal — and the round
		// happens in double, so 22345.6f (which is 22345.5996...
		// as a float) comes out as the clean 22345.6, not a
		// float32 widening tail.
		const double RoundedPlaytime = FMath::FloorToDouble(static_cast<double>(Save->PlaytimeSeconds) * 10.0 + 0.5) / 10.0;
		Payload->SetNumberField(TEXT("playtime_seconds"), RoundedPlaytime);

		TArray<TSharedPtr<FJsonValue>> DialogueArray;
		for (const FDialoguePick& Pick : Save->DialogueLog)
		{
			TSharedRef<FJsonObject> PickObject = MakeShareable(new FJsonObject());
			PickObject->SetStringField(TEXT("beat"), Pick.BeatId.ToString());
			PickObject->SetStringField(TEXT("tag"), Pick.Tag.ToString());
			PickObject->SetBoolField(TEXT("timed_out"), Pick.bTimedOut);
			DialogueArray.Add(MakeShareable(new FJsonValueObject(PickObject)));
		}
		Payload->SetArrayField(TEXT("dialogue_log"), DialogueArray);

		// Scrip purchases (code sprint 43): item id -> times
		// bought, the same shape as the UE JSON sidecar's
		// scrip_purchases (NameIntMap, sorted keys). The counts
		// are integers in the Python file — the serializers'
		// PythonIntObjectFields rule writes them bare ("2", not
		// "2.0"), so the checksum covers the same canonical
		// form Python's json.dumps produces.
		Payload->SetObjectField(TEXT("scrip_purchases"), NameIntMap(Save->ScripPurchases));

		Payload->SetBoolField(TEXT("ngplus"), Save->bNewGamePlus);
		Payload->SetNumberField(TEXT("ngplus_cycles"), Save->NewGamePlusCycles);
		Payload->SetArrayField(TEXT("ngplus_chapters"), NameArray(Save->NewGamePlusChapters));
		Payload->SetStringField(TEXT("label"), PythonSlotLabel(Save));
		return Payload;
	}

	// Verify a save's checksum (code sprint 14, ECHO-CODE-14).
	// Mirrors game_state.py validate_save_dict exactly: a save
	// with NO checksum field is a legacy (pre-v4) save and passes
	// (the checksum is not required); a save whose checksum is
	// present but WRONG fails with the Python's own error words.
	// The checksum is SHA-256 over the canonical JSON of the
	// payload WITHOUT the checksum field
	// (game_state.py _save_checksum), first 16 hex chars — the
	// same canonical form WritePythonSave signs with, so a file
	// this loader wrote verifies here.
	bool VerifySaveChecksum(const TSharedPtr<FJsonObject>& JsonObject, FString& OutError)
	{
		FString StoredChecksum;
		if (!JsonObject->TryGetStringField(TEXT("checksum"), StoredChecksum))
		{
			// No checksum field at all: legacy save, still
			// loadable — never corrupt for this.
			return true;
		}
		// Rebuild the payload without its checksum field and
		// canonicalize it. The copy shares the FJsonValue
		// pointers (no deep copy needed — nothing here mutates
		// a value, the checksum field is just left out).
		TSharedRef<FJsonObject> Payload = MakeShareable(new FJsonObject());
		for (const TPair<FString, TSharedPtr<FJsonValue>>& Pair : JsonObject->Values)
		{
			if (Pair.Key != TEXT("checksum"))
			{
				Payload->Values.Add(Pair.Key, Pair.Value);
			}
		}
		FString Canonical;
		AppendCanonicalObject(Canonical, Payload, PythonIntFields, true);
		const FString Expected = FEchoSha256::ShortHash(FEchoSha256::HashString(Canonical));
		if (StoredChecksum != Expected)
		{
			OutError = TEXT("checksum mismatch — file may be corrupt or tampered with");
			return false;
		}
		return true;
	}

	// Derive the scrip balance for a save that carries no `scrip`
	// field (code sprint 43, ECHO-CODE-43): a Python-format save.
	// Mirrors save_convert.py derive_scrip exactly — earned
	// (hub_economy.py PAYOUTS over QuestsDone, here the quest
	// table's ScripPayout) minus spent (hub_economy.py prices
	// over ScripPurchases, here the shop catalog's Price), never
	// below zero. A quest or item this build does not know
	// contributes nothing (an unknown quest pays 0 — FindQuest
	// returns null; an unknown item prices at 0 — FindItem
	// returns null), the same tolerant rule as
	// hub_economy.spent_scrip. A UE JSON always carries `scrip`,
	// so this only runs on Python-format files — the load that
	// used to leave Scrip at 0 (refunding spends on re-import)
	// now keeps the balance.
	int32 DeriveScripBalance(const UEchoSaveGame* Save)
	{
		int32 Earned = 0;
		for (const FName& QuestId : Save->QuestsDone)
		{
			const FEchoQuestSpec* Spec = FEchoQuestData::FindQuest(QuestId);
			if (Spec)
			{
				Earned += Spec->ScripPayout;
			}
		}
		int32 Spent = 0;
		for (const TPair<FName, int32>& Pair : Save->ScripPurchases)
		{
			const FEchoScripShopItem* Item = FEchoScripShopData::FindItem(Pair.Key);
			if (Item)
			{
				Spent += Item->Price * FMath::Max(0, Pair.Value);
			}
		}
		return FMath::Max(0, Earned - Spent);
	}
}

// -- UEchoSaveLoader -------------------------------------------------------

UEchoSaveGame* UEchoSaveLoader::LoadFromJsonString(const FString& JsonString, bool& bOutSuccess, FString& OutError)
{
	bOutSuccess = false;
	OutError = TEXT("");

	TSharedPtr<FJsonObject> JsonObject;
	const TSharedRef<TJsonReader<>> Reader = TJsonReaderFactory<TCHAR>::Create(JsonString);
	if (!FJsonSerializer::Deserialize(Reader, JsonObject) || !JsonObject.IsValid())
	{
		OutError = TEXT("save is not valid JSON");
		return nullptr;
	}

	// The one hard refusal: a save NEWER than this build. A newer
	// save may carry fields this build cannot honour, so the slot
	// is refused and the caller starts fresh — the same rule as
	// AEchoGameMode::LoadSaveFromSlot. A missing version is a legacy
	// save and loads at the current version.
	double VersionNumber = 0.0;
	if (JsonObject->TryGetNumberField(TEXT("save_version"), VersionNumber))
	{
		if (FMath::RoundToInt(VersionNumber) > UEchoSaveGame::SaveVersion)
		{
			OutError = FString::Printf(TEXT("save_version %d is newer than this build (%d)"),
				FMath::RoundToInt(VersionNumber), UEchoSaveGame::SaveVersion);
			return nullptr;
		}
	}

	// The checksum (code sprint 14): a present-but-wrong checksum
	// refuses the save — the file may be corrupt or tampered with.
	// A missing checksum is a legacy save and loads (see
	// VerifySaveChecksum). This runs before any field is read, so
	// a tampered file never half-loads.
	if (!VerifySaveChecksum(JsonObject, OutError))
	{
		return nullptr;
	}

	UEchoSaveGame* Save = NewObject<UEchoSaveGame>(GetTransientPackage());
	Save->SaveFileVersion = UEchoSaveGame::SaveVersion;

	// Slot: the Python save has no slot name (it comes from the
	// filename), so the UE JSON carries it. An unknown slot name is
	// a data error, not a crash — fall back to the default slot.
	FString SlotName;
	if (JsonObject->TryGetStringField(TEXT("slot_name"), SlotName) && IsValidSlotName(SlotName))
	{
		Save->SlotName = SlotName;
	}
	else
	{
		Save->SlotName = TEXT("slot_1");
	}

	// Chapter / state: unknown values fall back to the prologue
	// (P / S0), exactly like game_state.from_dict.
	FString ChapterString;
	if (JsonObject->TryGetStringField(TEXT("chapter"), ChapterString))
	{
		const FName Chapter(ChapterString);
		Save->CurrentChapter = FEchoTimelineData::GetChapterIndex(Chapter) >= 0 ? Chapter : FName(TEXT("P"));
	}
	FString StateString;
	if (JsonObject->TryGetStringField(TEXT("timeline_sid"), StateString))
	{
		const ETimelineState State = FEchoTimelineData::StateFromString(StateString);
		Save->TimelineState = State != ETimelineState::Invalid ? State : ETimelineState::S0;
	}

	TArray<FString> Names;
	if (GetStringArray(JsonObject, TEXT("completed_beats"), Names))
	{
		for (const FString& Beat : Names)
		{
			Save->CompletedBeats.Add(FName(Beat));
		}
	}

	TMap<FString, FString> Choices;
	if (GetStringMap(JsonObject, TEXT("choices"), Choices))
	{
		for (const TPair<FString, FString>& Pair : Choices)
		{
			Save->Choices.Add(FName(Pair.Key), FName(Pair.Value));
		}
	}

	Names.Empty();
	if (GetStringArray(JsonObject, TEXT("quests_done"), Names))
	{
		for (const FString& Quest : Names)
		{
			Save->QuestsDone.Add(FName(Quest));
		}
	}
	Names.Empty();
	if (GetStringArray(JsonObject, TEXT("flags"), Names))
	{
		for (const FString& Flag : Names)
		{
			Save->Flags.Add(FName(Flag));
		}
	}

	// Erased log: [quest-or-conversation id, from_state,
	// to_state] triples (ECHO-CODE-40: the first element is
	// an untyped id — a quest id or a hub conversation id —
	// and only the two states are validated). A short or
	// malformed entry is skipped, never a crash.
	const TArray<TSharedPtr<FJsonValue>>* ErasedArray = nullptr;
	if (JsonObject->TryGetArrayField(TEXT("erased_log"), ErasedArray) && ErasedArray)
	{
		for (const TSharedPtr<FJsonValue>& EntryValue : *ErasedArray)
		{
			const TArray<TSharedPtr<FJsonValue>>* Entry = nullptr;
			if (!EntryValue.IsValid() || !EntryValue->TryGetArray(Entry) || !Entry || Entry->Num() != 3)
			{
				continue;
			}
			FString Quest, From, To;
			if (!(*Entry)[0]->TryGetString(Quest) || !(*Entry)[1]->TryGetString(From) || !(*Entry)[2]->TryGetString(To))
			{
				continue;
			}
			FEchoErasedEntry Erased;
			Erased.QuestId = FName(Quest);
			Erased.FromState = FEchoTimelineData::StateFromString(From);
			Erased.ToState = FEchoTimelineData::StateFromString(To);
			Save->ErasedLog.Add(Erased);
		}
	}

	double Headache = 0.0;
	if (JsonObject->TryGetNumberField(TEXT("headache"), Headache))
	{
		Save->Headache = FMath::Clamp(static_cast<float>(Headache), 0.0f, 100.0f);
	}
	double Playtime = 0.0;
	if (JsonObject->TryGetNumberField(TEXT("playtime_seconds"), Playtime))
	{
		Save->PlaytimeSeconds = FMath::Max(0.0f, static_cast<float>(Playtime));
	}

	// Dialogue log: {beat, tag, timed_out} objects, in order. An
	// entry missing beat or tag is skipped, not fatal.
	const TArray<TSharedPtr<FJsonValue>>* DialogueArray = nullptr;
	if (JsonObject->TryGetArrayField(TEXT("dialogue_log"), DialogueArray) && DialogueArray)
	{
		for (const TSharedPtr<FJsonValue>& EntryValue : *DialogueArray)
		{
			const TSharedPtr<FJsonObject>* Entry = nullptr;
			if (!EntryValue.IsValid() || !EntryValue->TryGetObject(Entry) || !Entry || !(*Entry).IsValid())
			{
				continue;
			}
			FString Beat, Tag;
			if (!(*Entry)->TryGetStringField(TEXT("beat"), Beat) || !(*Entry)->TryGetStringField(TEXT("tag"), Tag))
			{
				continue;
			}
			FDialoguePick Pick;
			Pick.BeatId = FName(Beat);
			Pick.Tag = FName(Tag);
			bool bTimedOut = false;
			(*Entry)->TryGetBoolField(TEXT("timed_out"), bTimedOut);
			Pick.bTimedOut = bTimedOut;
			Save->DialogueLog.Add(Pick);
		}
	}

	bool bNewGamePlus = false;
	if (JsonObject->TryGetBoolField(TEXT("ngplus"), bNewGamePlus))
	{
		Save->bNewGamePlus = bNewGamePlus;
	}
	double NgPlusCycles = 0.0;
	if (JsonObject->TryGetNumberField(TEXT("ngplus_cycles"), NgPlusCycles))
	{
		Save->NewGamePlusCycles = FMath::Max(0, FMath::RoundToInt(NgPlusCycles));
	}
	Names.Empty();
	if (GetStringArray(JsonObject, TEXT("ngplus_chapters"), Names))
	{
		for (const FString& Chapter : Names)
		{
			// Only known chapters are kept, like from_dict.
			if (FEchoTimelineData::GetChapterIndex(FName(Chapter)) >= 0)
			{
				Save->NewGamePlusChapters.Add(FName(Chapter));
			}
		}
	}

	// Derived fields (save_convert.py computes them from the Python
	// save; they travel in the UE JSON so the C++ game does not have
	// to re-derive them). All three are optional — a UE JSON without
	// them loads with empty progress, which the game re-derives.
	Names.Empty();
	if (GetStringArray(JsonObject, TEXT("ending_lenses_earned"), Names))
	{
		for (const FString& Lens : Names)
		{
			Save->EndingLensesEarned.Add(FName(Lens));
		}
	}
	TMap<FString, int32> Progress;
	if (GetIntMap(JsonObject, TEXT("trial_progress"), Progress))
	{
		for (const TPair<FString, int32>& Pair : Progress)
		{
			Save->TrialProgress.Add(FName(Pair.Key), Pair.Value);
		}
	}
	Progress.Empty();
	if (GetIntMap(JsonObject, TEXT("anchor_progress"), Progress))
	{
		for (const TPair<FString, int32>& Pair : Progress)
		{
			Save->AnchorProgress.Add(FName(Pair.Key), Pair.Value);
		}
	}
	// Scrip: the UE JSON carries the balance, so this field is
	// present on every sidecar load. A Python-format save carries
	// none (Python derives the balance), so the field is optional
	// here — and when it is absent the balance is derived below,
	// after scrip_purchases is read (DeriveScripBalance, code
	// sprint 43: earned minus spent, never below zero), instead
	// of loading as 0, which refunded spends on re-import.
	bool bHasScripField = false;
	double Scrip = 0.0;
	if (JsonObject->TryGetNumberField(TEXT("scrip"), Scrip))
	{
		bHasScripField = true;
		Save->Scrip = FMath::Max(0, FMath::RoundToInt(Scrip));
	}

	// Scrip purchases (code sprint 42): item id -> times bought.
	// Optional — a UE JSON without it loads with no purchases
	// (the pre-shop saves), and a negative count is clamped
	// the way a negative scrip balance is. The Python-format
	// export writes it too since code sprint 43 (game_state.py
	// scrip_purchases), so this travels in both formats now —
	// the sidecar-only gap sprint 42 named is closed.
	Progress.Empty();
	if (GetIntMap(JsonObject, TEXT("scrip_purchases"), Progress))
	{
		for (const TPair<FString, int32>& Pair : Progress)
		{
			Save->ScripPurchases.Add(FName(Pair.Key), FMath::Max(0, Pair.Value));
		}
	}

	// No `scrip` field: a Python-format save. Derive the balance
	// from the quests done and the purchases (DeriveScripBalance
	// above) — earned minus spent, never below zero — so a
	// Python export and re-import keeps the balance. QuestsDone
	// and ScripPurchases are both read by now.
	if (!bHasScripField)
	{
		Save->Scrip = DeriveScripBalance(Save);
	}

	// The checksum was verified up front (VerifySaveChecksum,
	// code sprint 14): a present-but-wrong checksum refused the
	// load before any field was read, and a missing checksum is a
	// legacy save. The label is kept when present; the game mode
	// rebuilds it on the next save anyway.
	FString Label;
	if (JsonObject->TryGetStringField(TEXT("label"), Label) && !Label.IsEmpty())
	{
		Save->SlotLabel = Label;
	}
	else
	{
		Save->SlotLabel = Save->BuildSlotLabel();
	}

	bOutSuccess = true;
	return Save;
}

bool UEchoSaveLoader::SaveToJsonString(const UEchoSaveGame* Save, FString& OutJson)
{
	if (!Save)
	{
		return false;
	}

	TSharedRef<FJsonObject> JsonObject = MakeShareable(new FJsonObject());
	JsonObject->SetNumberField(TEXT("save_version"), Save->SaveFileVersion);
	JsonObject->SetStringField(TEXT("slot_name"), Save->SlotName);
	// The label is rebuilt from the live fields (playtime accrues),
	// matching what AEchoGameMode::SaveToSlot writes.
	JsonObject->SetStringField(TEXT("label"), Save->BuildSlotLabel());
	JsonObject->SetStringField(TEXT("chapter"), Save->CurrentChapter.ToString());
	JsonObject->SetStringField(TEXT("timeline_sid"), FEchoTimelineData::StateToString(Save->TimelineState));
	JsonObject->SetArrayField(TEXT("completed_beats"), NameArray(Save->CompletedBeats));

	TSharedRef<FJsonObject> ChoicesObject = MakeShareable(new FJsonObject());
	TArray<FName> ChoiceKeys;
	Save->Choices.GetKeys(ChoiceKeys);
	ChoiceKeys.Sort([](const FName& A, const FName& B) { return A.ToString() < B.ToString(); });
	for (const FName& Key : ChoiceKeys)
	{
		const FName* Tag = Save->Choices.Find(Key);
		ChoicesObject->SetStringField(Key.ToString(), Tag ? Tag->ToString() : TEXT(""));
	}
	JsonObject->SetObjectField(TEXT("choices"), ChoicesObject);

	JsonObject->SetArrayField(TEXT("quests_done"), NameArray(Save->QuestsDone));

	TArray<TSharedPtr<FJsonValue>> ErasedArray;
	for (const FEchoErasedEntry& Entry : Save->ErasedLog)
	{
		TArray<TSharedPtr<FJsonValue>> Triple;
		Triple.Add(MakeStringValue(Entry.QuestId.ToString()));
		Triple.Add(MakeStringValue(FEchoTimelineData::StateToString(Entry.FromState)));
		Triple.Add(MakeStringValue(FEchoTimelineData::StateToString(Entry.ToState)));
		ErasedArray.Add(MakeShareable(new FJsonValueArray(Triple)));
	}
	JsonObject->SetArrayField(TEXT("erased_log"), ErasedArray);

	JsonObject->SetArrayField(TEXT("flags"), NameArray(Save->Flags));
	JsonObject->SetNumberField(TEXT("headache"), Save->Headache);
	JsonObject->SetNumberField(TEXT("playtime_seconds"), Save->PlaytimeSeconds);

	TArray<TSharedPtr<FJsonValue>> DialogueArray;
	for (const FDialoguePick& Pick : Save->DialogueLog)
	{
		TSharedRef<FJsonObject> PickObject = MakeShareable(new FJsonObject());
		PickObject->SetStringField(TEXT("beat"), Pick.BeatId.ToString());
		PickObject->SetStringField(TEXT("tag"), Pick.Tag.ToString());
		PickObject->SetBoolField(TEXT("timed_out"), Pick.bTimedOut);
		DialogueArray.Add(MakeShareable(new FJsonValueObject(PickObject)));
	}
	JsonObject->SetArrayField(TEXT("dialogue_log"), DialogueArray);

	JsonObject->SetBoolField(TEXT("ngplus"), Save->bNewGamePlus);
	JsonObject->SetNumberField(TEXT("ngplus_cycles"), Save->NewGamePlusCycles);
	JsonObject->SetArrayField(TEXT("ngplus_chapters"), NameArray(Save->NewGamePlusChapters));
	JsonObject->SetArrayField(TEXT("ending_lenses_earned"), NameArray(Save->EndingLensesEarned));
	JsonObject->SetObjectField(TEXT("trial_progress"), NameIntMap(Save->TrialProgress));
	JsonObject->SetObjectField(TEXT("anchor_progress"), NameIntMap(Save->AnchorProgress));
	JsonObject->SetNumberField(TEXT("scrip"), Save->Scrip);
	JsonObject->SetObjectField(TEXT("scrip_purchases"), NameIntMap(Save->ScripPurchases));

	// No checksum field: the UE JSON carries none by design (the
	// Python-format writer WritePythonSave below is the one that
	// signs a save — the UE JSON sidecar stays unsigned, and
	// save_convert.py adds a checksum when converting it back).
	// Load-side verification (code sprint 14) therefore only
	// bites on Python-format saves, which carry one; a UE JSON
	// without one loads as a legacy save.
	TSharedRef<TJsonWriter<>> Writer = TJsonWriterFactory<TCHAR>::Create(&OutJson);
	return FJsonSerializer::Serialize(JsonObject, Writer);
}

bool UEchoSaveLoader::WritePythonSave(const UEchoSaveGame* Save, FString& OutJson)
{
	if (!Save)
	{
		return false;
	}
	if (!FMath::IsFinite(Save->Headache) || !FMath::IsFinite(Save->PlaytimeSeconds))
	{
		// Python's json.dumps would write Infinity / NaN, which
		// is not valid JSON — refuse instead of writing a file
		// the Python side cannot parse.
		UE_LOG(LogTemp, Warning, TEXT("ECHO: cannot write a Python save: headache / playtime is not finite."));
		return false;
	}

	// The payload, without its checksum yet.
	TSharedRef<FJsonObject> Payload = BuildPythonSaveObject(Save);

	// The checksum is over the canonical form WITHOUT the
	// checksum field (game_state.py _save_checksum).
	FString Canonical;
	AppendCanonicalObject(Canonical, Payload, PythonIntFields, true);
	const FString Checksum = FEchoSha256::ShortHash(FEchoSha256::HashString(Canonical));
	Payload->SetStringField(TEXT("checksum"), Checksum);

	// The file form: Python's json.dump(indent=2, sort_keys=True).
	// The checksum travels in the file (in sorted position, after
	// "chapter"), and validate_save_dict recomputes it over the
	// payload without it — so this file validates clean.
	OutJson.Reset();
	AppendPrettyObject(OutJson, Payload, PythonIntFields, true, 0);
	return true;
}

bool UEchoSaveLoader::WritePythonSaveToFile(const UEchoSaveGame* Save, const FString& FilePath)
{
	FString JsonString;
	if (!WritePythonSave(Save, JsonString))
	{
		return false;
	}
	return FFileHelper::SaveStringToFile(JsonString, *FilePath);
}

UEchoSaveGame* UEchoSaveLoader::LoadFromFile(const FString& FilePath, bool& bOutSuccess, FString& OutError)
{
	bOutSuccess = false;
	OutError = TEXT("");

	FString JsonString;
	if (!FFileHelper::LoadFileToString(JsonString, *FilePath))
	{
		OutError = FString::Printf(TEXT("could not read save file '%s'"), *FilePath);
		return nullptr;
	}
	return LoadFromJsonString(JsonString, bOutSuccess, OutError);
}

bool UEchoSaveLoader::SaveToFile(const UEchoSaveGame* Save, const FString& FilePath)
{
	FString JsonString;
	if (!SaveToJsonString(Save, JsonString))
	{
		return false;
	}
	return FFileHelper::SaveStringToFile(JsonString, *FilePath);
}

bool UEchoSaveLoader::DeleteFile(const FString& FilePath)
{
	// Gone afterwards counts as deleted: a file that never
	// existed is not a failure, so deleting an empty slot
	// succeeds. An empty path is nothing to delete.
	if (FilePath.IsEmpty())
	{
		return true;
	}
	IFileManager& FileManager = IFileManager::Get();
	if (!FileManager.FileExists(*FilePath))
	{
		return true;
	}
	return FileManager.Delete(*FilePath);
}

bool UEchoSaveLoader::ValidateJsonString(const FString& JsonString, FString& OutError)
{
	OutError = TEXT("");

	TSharedPtr<FJsonObject> JsonObject;
	const TSharedRef<TJsonReader<>> Reader = TJsonReaderFactory<TCHAR>::Create(JsonString);
	if (!FJsonSerializer::Deserialize(Reader, JsonObject) || !JsonObject.IsValid())
	{
		OutError = TEXT("save is not valid JSON");
		return false;
	}

	double VersionNumber = 0.0;
	if (!JsonObject->TryGetNumberField(TEXT("save_version"), VersionNumber))
	{
		OutError = TEXT("save has no save_version");
		return false;
	}
	if (FMath::RoundToInt(VersionNumber) > UEchoSaveGame::SaveVersion)
	{
		OutError = FString::Printf(TEXT("save_version %d is newer than this build (%d)"),
			FMath::RoundToInt(VersionNumber), UEchoSaveGame::SaveVersion);
		return false;
	}

	// The checksum (code sprint 14): the same rule as
	// validate_save_dict — a present-but-wrong checksum is an
	// error, a missing checksum is a legacy save and passes.
	if (!VerifySaveChecksum(JsonObject, OutError))
	{
		return false;
	}

	FString SlotName;
	if (JsonObject->TryGetStringField(TEXT("slot_name"), SlotName) && !IsValidSlotName(SlotName))
	{
		OutError = FString::Printf(TEXT("unknown slot '%s'"), *SlotName);
		return false;
	}

	FString ChapterString;
	if (JsonObject->TryGetStringField(TEXT("chapter"), ChapterString)
		&& FEchoTimelineData::GetChapterIndex(FName(ChapterString)) < 0)
	{
		OutError = FString::Printf(TEXT("unknown chapter '%s'"), *ChapterString);
		return false;
	}
	FString StateString;
	if (JsonObject->TryGetStringField(TEXT("timeline_sid"), StateString)
		&& FEchoTimelineData::StateFromString(StateString) == ETimelineState::Invalid)
	{
		OutError = FString::Printf(TEXT("unknown timeline state '%s'"), *StateString);
		return false;
	}

	double Headache = 0.0;
	if (JsonObject->TryGetNumberField(TEXT("headache"), Headache)
		&& (Headache < 0.0 || Headache > 100.0))
	{
		OutError = FString::Printf(TEXT("headache %f is out of range 0..100"), Headache);
		return false;
	}
	double Playtime = 0.0;
	if (JsonObject->TryGetNumberField(TEXT("playtime_seconds"), Playtime) && Playtime < 0.0)
	{
		OutError = FString::Printf(TEXT("playtime_seconds %f is negative"), Playtime);
		return false;
	}

	const TArray<FString> ListFields = {TEXT("completed_beats"), TEXT("flags"), TEXT("quests_done")};
	for (const FString& Field : ListFields)
	{
		if (!JsonObject->HasField(Field))
		{
			continue;
		}
		const TArray<TSharedPtr<FJsonValue>>* ListArray = nullptr;
		if (!JsonObject->TryGetArrayField(Field, ListArray) || !ListArray)
		{
			OutError = FString::Printf(TEXT("%s is not a list"), *Field);
			return false;
		}
		for (const TSharedPtr<FJsonValue>& Value : *ListArray)
		{
			FString Item;
			if (!Value.IsValid() || !Value->TryGetString(Item))
			{
				OutError = FString::Printf(TEXT("%s contains a non-string entry"), *Field);
				return false;
			}
		}
	}

	const TArray<TSharedPtr<FJsonValue>>* DialogueArray = nullptr;
	if (JsonObject->HasField(TEXT("dialogue_log")))
	{
		if (!JsonObject->TryGetArrayField(TEXT("dialogue_log"), DialogueArray) || !DialogueArray)
		{
			OutError = TEXT("dialogue_log is not a list");
			return false;
		}
		for (const TSharedPtr<FJsonValue>& EntryValue : *DialogueArray)
		{
			const TSharedPtr<FJsonObject>* Entry = nullptr;
			FString Beat, Tag;
			if (!EntryValue.IsValid() || !EntryValue->TryGetObject(Entry) || !Entry || !(*Entry).IsValid()
				|| !(*Entry)->TryGetStringField(TEXT("beat"), Beat) || !(*Entry)->TryGetStringField(TEXT("tag"), Tag))
			{
				OutError = TEXT("dialogue_log entry is missing beat/tag");
				return false;
			}
		}
	}

	const TArray<TSharedPtr<FJsonValue>>* ErasedArray = nullptr;
	if (JsonObject->HasField(TEXT("erased_log")))
	{
		if (!JsonObject->TryGetArrayField(TEXT("erased_log"), ErasedArray) || !ErasedArray)
		{
			OutError = TEXT("erased_log is not a list");
			return false;
		}
		for (const TSharedPtr<FJsonValue>& EntryValue : *ErasedArray)
		{
			const TArray<TSharedPtr<FJsonValue>>* Entry = nullptr;
			if (!EntryValue.IsValid() || !EntryValue->TryGetArray(Entry) || !Entry || Entry->Num() != 3)
			{
				OutError = TEXT("erased_log entry is not [quest, from_state, to_state]");
				return false;
			}
			FString From, To;
			if (!(*Entry)[1]->TryGetString(From) || !(*Entry)[2]->TryGetString(To)
				|| FEchoTimelineData::StateFromString(From) == ETimelineState::Invalid
				|| FEchoTimelineData::StateFromString(To) == ETimelineState::Invalid)
			{
				OutError = TEXT("erased_log entry has an unknown timeline state");
				return false;
			}
		}
	}

	TArray<FString> Lenses;
	if (JsonObject->HasField(TEXT("ending_lenses_earned"))
		&& !GetStringArray(JsonObject, TEXT("ending_lenses_earned"), Lenses))
	{
		OutError = TEXT("ending_lenses_earned is not a list");
		return false;
	}

	const TArray<FString> ProgressFields = {TEXT("trial_progress"), TEXT("anchor_progress"),
		TEXT("scrip_purchases")};
	for (const FString& Field : ProgressFields)
	{
		if (!JsonObject->HasField(Field))
		{
			continue;
		}
		const TSharedPtr<FJsonObject>* ProgressObject = nullptr;
		if (!JsonObject->TryGetObjectField(Field, ProgressObject) || !ProgressObject || !(*ProgressObject).IsValid())
		{
			OutError = FString::Printf(TEXT("%s is not an object"), *Field);
			return false;
		}
		for (const TPair<FString, TSharedPtr<FJsonValue>>& Pair : (*ProgressObject)->Values)
		{
			double Count = 0.0;
			if (!Pair.Value.IsValid() || !Pair.Value->TryGetNumber(Count) || Count < 0.0)
			{
				OutError = FString::Printf(TEXT("%s[%s] is not a non-negative integer"), *Field, *Pair.Key);
				return false;
			}
		}
	}

	double Scrip = 0.0;
	if (JsonObject->TryGetNumberField(TEXT("scrip"), Scrip) && Scrip < 0.0)
	{
		OutError = TEXT("scrip is negative");
		return false;
	}

	return true;
}

bool UEchoSaveLoader::IsValidSlotName(const FString& SlotName)
{
	return SlotName == TEXT("slot_1") || SlotName == TEXT("slot_2") || SlotName == TEXT("slot_3")
		|| SlotName == TEXT("autosave") || SlotName == TEXT("quick");
}
