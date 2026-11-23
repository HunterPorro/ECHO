// Player settings — implementation.

#include "EchoSettings.h"
#include "Dom/JsonObject.h"
#include "Misc/FileHelper.h"
#include "Misc/Paths.h"
#include "Serialization/JsonReader.h"
#include "Serialization/JsonSerializer.h"
#include "Serialization/JsonWriter.h"

namespace
{
	int32 ClampVolume(int32 Value)
	{
		return FMath::Clamp(Value, 0, 100);
	}

	int32 GetIntField(const TSharedPtr<FJsonObject>& JsonObject, const FString& FieldName, int32 DefaultValue)
	{
		double Number = 0.0;
		if (!JsonObject.IsValid() || !JsonObject->TryGetNumberField(FieldName, Number))
		{
			return DefaultValue;
		}
		return FMath::RoundToInt(Number);
	}

	bool GetBoolField(const TSharedPtr<FJsonObject>& JsonObject, const FString& FieldName, bool DefaultValue)
	{
		bool Value = DefaultValue;
		if (!JsonObject.IsValid() || !JsonObject->TryGetBoolField(FieldName, Value))
		{
			return DefaultValue;
		}
		return Value;
	}

	FString GetStringField(const TSharedPtr<FJsonObject>& JsonObject, const FString& FieldName, const FString& DefaultValue)
	{
		FString Value;
		if (!JsonObject.IsValid() || !JsonObject->TryGetStringField(FieldName, Value))
		{
			return DefaultValue;
		}
		return Value;
	}
}

// -- FEchoPlayerSettings ---------------------------------------------------

bool FEchoPlayerSettings::ToJson(TSharedRef<FJsonObject> OutObject) const
{
	// The menus.py to_dict shape, field for field. The difficulty
	// is written as the Python string ("story" / "standard" /
	// "hard") so the Python directors read the same file.
	OutObject->SetNumberField(TEXT("settings_version"), SettingsVersion);
	OutObject->SetNumberField(TEXT("master_volume"), MasterVolume);
	OutObject->SetNumberField(TEXT("music_volume"), MusicVolume);
	OutObject->SetNumberField(TEXT("sfx_volume"), SfxVolume);
	OutObject->SetNumberField(TEXT("vo_volume"), VoVolume);
	OutObject->SetNumberField(TEXT("ambience_volume"), AmbienceVolume);
	OutObject->SetBoolField(TEXT("subtitles"), bSubtitles);
	OutObject->SetNumberField(TEXT("subtitle_size"), SubtitleSize);
	OutObject->SetBoolField(TEXT("subtitle_background"), bSubtitleBackground);
	OutObject->SetStringField(TEXT("difficulty"), EchoSettings::DifficultyToString(Difficulty));
	OutObject->SetStringField(TEXT("colourblind_mode"), ColourblindMode.ToString());
	OutObject->SetBoolField(TEXT("photosensitivity"), bPhotosensitivity);
	OutObject->SetNumberField(TEXT("camera_shake"), CameraShake);
	OutObject->SetStringField(TEXT("photosensitivity_mode"), PhotosensitivityMode.ToString());
	OutObject->SetBoolField(TEXT("high_contrast"), bHighContrast);
	OutObject->SetBoolField(TEXT("tts_enabled"), bTextToSpeech);
	OutObject->SetNumberField(TEXT("tts_rate"), TtsRate);
	OutObject->SetBoolField(TEXT("head_bob"), bHeadBob);
	OutObject->SetNumberField(TEXT("headache_vignette"), HeadacheVignette);
	OutObject->SetBoolField(TEXT("reduce_motion"), bReduceMotion);
	return true;
}

void FEchoPlayerSettings::FromJson(const TSharedPtr<FJsonObject>& JsonObject)
{
	if (!JsonObject.IsValid())
	{
		return;
	}

	// Tolerant load (menus.py from_dict): a missing field keeps
	// its default, a bad value clamps, an unknown difficulty /
	// colour-blind / photosensitivity value is ignored (the
	// default stands). Nothing here ever throws.
	MasterVolume = ClampVolume(GetIntField(JsonObject, TEXT("master_volume"), MasterVolume));
	MusicVolume = ClampVolume(GetIntField(JsonObject, TEXT("music_volume"), MusicVolume));
	SfxVolume = ClampVolume(GetIntField(JsonObject, TEXT("sfx_volume"), SfxVolume));
	VoVolume = ClampVolume(GetIntField(JsonObject, TEXT("vo_volume"), VoVolume));
	AmbienceVolume = ClampVolume(GetIntField(JsonObject, TEXT("ambience_volume"), AmbienceVolume));

	bSubtitles = GetBoolField(JsonObject, TEXT("subtitles"), bSubtitles);
	SubtitleSize = FMath::Clamp(GetIntField(JsonObject, TEXT("subtitle_size"), SubtitleSize), 75, 150);
	bSubtitleBackground = GetBoolField(JsonObject, TEXT("subtitle_background"), bSubtitleBackground);

	// Difficulty: only the three Python names are accepted.
	const FString DifficultyName = GetStringField(JsonObject, TEXT("difficulty"), TEXT(""));
	if (DifficultyName == TEXT("story") || DifficultyName == TEXT("standard") || DifficultyName == TEXT("hard"))
	{
		Difficulty = EchoSettings::DifficultyFromString(DifficultyName);
	}

	// Colour-blind mode: only the four Python names are accepted.
	const FString ColourblindName = GetStringField(JsonObject, TEXT("colourblind_mode"), TEXT(""));
	if (ColourblindName == TEXT("none") || ColourblindName == TEXT("protan")
		|| ColourblindName == TEXT("deutan") || ColourblindName == TEXT("tritan"))
	{
		ColourblindMode = FName(ColourblindName);
	}

	bPhotosensitivity = GetBoolField(JsonObject, TEXT("photosensitivity"), bPhotosensitivity);
	CameraShake = ClampVolume(GetIntField(JsonObject, TEXT("camera_shake"), CameraShake));

	// Photosensitivity mode: only off / reduce / strict.
	const FString PhotosensitivityName = GetStringField(JsonObject, TEXT("photosensitivity_mode"), TEXT(""));
	if (PhotosensitivityName == TEXT("off") || PhotosensitivityName == TEXT("reduce")
		|| PhotosensitivityName == TEXT("strict"))
	{
		PhotosensitivityMode = FName(PhotosensitivityName);
	}

	bHighContrast = GetBoolField(JsonObject, TEXT("high_contrast"), bHighContrast);
	bTextToSpeech = GetBoolField(JsonObject, TEXT("tts_enabled"), bTextToSpeech);
	double TtsRateNumber = TtsRate;
	if (JsonObject->TryGetNumberField(TEXT("tts_rate"), TtsRateNumber))
	{
		TtsRate = FMath::Clamp(static_cast<float>(TtsRateNumber), 0.5f, 2.0f);
	}
	bHeadBob = GetBoolField(JsonObject, TEXT("head_bob"), bHeadBob);
	HeadacheVignette = ClampVolume(GetIntField(JsonObject, TEXT("headache_vignette"), HeadacheVignette));
	bReduceMotion = GetBoolField(JsonObject, TEXT("reduce_motion"), bReduceMotion);
}

FString FEchoPlayerSettings::GetSettingsFilePath()
{
	return FPaths::Combine(FPaths::ProjectSavedDir(), ECHO_SETTINGS_FILENAME);
}

FEchoPlayerSettings FEchoPlayerSettings::LoadFromFile()
{
	FEchoPlayerSettings Settings;
	FString JsonString;
	if (!FFileHelper::LoadFileToString(JsonString, *GetSettingsFilePath()))
	{
		// No settings file yet (first run): the defaults stand.
		return Settings;
	}

	TSharedPtr<FJsonObject> JsonObject;
	const TSharedRef<TJsonReader<>> Reader = TJsonReaderFactory<TCHAR>::Create(JsonString);
	if (!FJsonSerializer::Deserialize(Reader, JsonObject) || !JsonObject.IsValid())
	{
		// A corrupt settings file is not a crash: the defaults
		// stand, and the next save overwrites it.
		UE_LOG(LogTemp, Warning, TEXT("ECHO: settings file is not valid JSON; using defaults."));
		return Settings;
	}

	Settings.FromJson(JsonObject);
	return Settings;
}

bool FEchoPlayerSettings::SaveToFile() const
{
	TSharedRef<FJsonObject> JsonObject = MakeShareable(new FJsonObject());
	ToJson(JsonObject);
	FString JsonString;
	TSharedRef<TJsonWriter<>> Writer = TJsonWriterFactory<TCHAR>::Create(&JsonString);
	if (!FJsonSerializer::Serialize(JsonObject, Writer))
	{
		return false;
	}
	return FFileHelper::SaveStringToFile(JsonString, *GetSettingsFilePath());
}

// -- Difficulty name mapping -------------------------------------------------

namespace EchoSettings
{
	FString DifficultyToString(EEchoDifficultyMode Mode)
	{
		switch (Mode)
		{
		case EEchoDifficultyMode::Story:
			return TEXT("story");
		case EEchoDifficultyMode::Hard:
			return TEXT("hard");
		case EEchoDifficultyMode::Normal:
		default:
			// "standard" is the Python alias for Normal.
			return TEXT("standard");
		}
	}

	EEchoDifficultyMode DifficultyFromString(const FString& Name)
	{
		if (Name == TEXT("story"))
		{
			return EEchoDifficultyMode::Story;
		}
		if (Name == TEXT("hard"))
		{
			return EEchoDifficultyMode::Hard;
		}
		// "standard" and anything unrecognised: Normal (the Python
		// from_dict keeps its default on an unknown value).
		return EEchoDifficultyMode::Normal;
	}
}
