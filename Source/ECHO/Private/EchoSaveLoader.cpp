// Save loader — implementation.

#include "EchoSaveLoader.h"
#include "EchoSaveGame.h"
#include "EchoTimelineTypes.h"
#include "Dom/JsonObject.h"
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

	// Erased log: [quest, from_state, to_state] triples. A short
	// or malformed entry is skipped, never a crash.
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
	double Scrip = 0.0;
	if (JsonObject->TryGetNumberField(TEXT("scrip"), Scrip))
	{
		Save->Scrip = FMath::Max(0, FMath::RoundToInt(Scrip));
	}

	// The checksum is read but NOT verified (SHA-256 is not in UE's
	// public crypto API — the Python converter verified it before
	// writing this JSON). The label is kept when present; the game
	// mode rebuilds it on the next save anyway.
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

	// No checksum field: the C++ side cannot compute the Python
	// SHA-256 checksum, and save_convert.py adds one when converting
	// this JSON back to a Python save.
	TSharedRef<TJsonWriter<>> Writer = TJsonWriterFactory<TCHAR>::Create(&OutJson);
	return FJsonSerializer::Serialize(JsonObject, Writer);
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

	const TArray<FString> ProgressFields = {TEXT("trial_progress"), TEXT("anchor_progress")};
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
