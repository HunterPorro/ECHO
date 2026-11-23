// Player settings for ECHO (Unreal 5.8) — code sprint 13 (ECHO-CODE-13).
//
// Mirrors Content/Python/echo_kit/menus.py PlayerSettings, field
// for field, with the same defaults and the same clamps — nothing
// invented, nothing dropped. The Python directors are the source of
// truth; this struct only restates them in C++.
//
// The one deliberate difference is the file: the Python settings
// live in ECHO_settings.json in the Saved dir, separate from the
// campaign save (menus.py: "Settings save to ECHO_settings.json,
// never into the campaign save"). This struct loads and saves that
// same file, so a setting changed in the C++ pause menu is the
// setting the Python directors read, and vice versa.
//
// Difficulty: the Python difficulty is "story" / "standard" /
// "hard" (menus.py DIFFICULTIES); the C++ mode is
// EEchoDifficultyMode Story / Normal / Hard, and "standard" is the
// alias for Normal (EchoCombatTypes.h). The struct stores the C++
// enum; the JSON file stores the Python string.
//
// Volumes have no C++ audio session to apply to yet (audio.py is a
// Python spec; there is no C++ AudioSession) — the values are
// stored and persisted here, and the laptop step that builds the
// audio Blueprints reads them. Difficulty is the session value the
// game mode owns (AEchoGameMode::GetDifficulty); the encounter
// directors keep their per-placement Difficulty, which still wins
// per encounter — a future sprint can make directors default to
// the session value.

#pragma once

#include "CoreMinimal.h"
#include "EchoCombatTypes.h"
#include "EchoSettings.generated.h"

// One settings file, in the project's Saved dir.
#define ECHO_SETTINGS_FILENAME TEXT("ECHO_settings.json")

// Player settings (menus.py PlayerSettings). Defaults are the
// Python defaults; clamps are the Python clamps.
USTRUCT(BlueprintType)
struct FEchoPlayerSettings
{
	GENERATED_BODY()

	// Settings file version (menus.py SETTINGS_VERSION = 1).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Settings")
	int32 SettingsVersion = 1;

	// Volumes 0..100 (menus.py: master 80, music 70, sfx 80,
	// vo 90, ambience 70).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Settings")
	int32 MasterVolume = 80;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Settings")
	int32 MusicVolume = 70;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Settings")
	int32 SfxVolume = 80;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Settings")
	int32 VoVolume = 90;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Settings")
	int32 AmbienceVolume = 70;

	// Subtitles (menus.py: on, size 100% in 75..150, dark backing).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Settings")
	bool bSubtitles = true;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Settings")
	int32 SubtitleSize = 100;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Settings")
	bool bSubtitleBackground = true;

	// Difficulty (menus.py DIFFICULTIES: story / standard / hard).
	// Stored as the C++ enum; "standard" is Normal.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Settings")
	EEchoDifficultyMode Difficulty = EEchoDifficultyMode::Normal;

	// Colour-blind mode (menus.py COLOURBLIND_MODES: none /
	// protan / deutan / tritan).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Settings")
	FName ColourblindMode = TEXT("none");

	// Photosensitivity (accessibility.py PHOTOSENSITIVITY_MODES:
	// off / reduce / strict; default reduce).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Settings")
	bool bPhotosensitivity = false;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Settings")
	FName PhotosensitivityMode = TEXT("reduce");

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Settings")
	bool bHighContrast = false;

	// Text-to-speech for captions (accessibility.py tts_queue).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Settings")
	bool bTextToSpeech = false;

	// TTS rate 0.5..2.0.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Settings")
	float TtsRate = 1.0f;

	// Camera shake 0..100 percent, head bob on/off.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Settings")
	int32 CameraShake = 100;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Settings")
	bool bHeadBob = true;

	// Headache vignette strength 0..100 percent (hud.py: the
	// headache meter shows as a vignette/pulse, never a bar).
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Settings")
	int32 HeadacheVignette = 100;

	// Reduce motion: camera shake off, head bob off.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "ECHO|Settings")
	bool bReduceMotion = false;

	// -- JSON ---------------------------------------------------------
	// Write these settings as a JSON object (the menus.py
	// to_dict shape: settings_version + the same field names).
	// Returns false on a null object (never happens — the object
	// is created here).
	bool ToJson(TSharedRef<FJsonObject> OutObject) const;

	// Read settings from a parsed JSON object. Tolerant load,
	// like PlayerSettings.from_dict: missing fields keep their
	// defaults, bad values clamp, unknown difficulty /
	// colour-blind / photosensitivity values are ignored.
	void FromJson(const TSharedPtr<FJsonObject>& JsonObject);

	// -- File ---------------------------------------------------------
	// The settings file path: ECHO_settings.json in the project's
	// Saved dir.
	static FString GetSettingsFilePath();

	// Load from the settings file. A missing / unreadable / bad
	// file returns the defaults (never a crash) — the same rule
	// as the Python from_dict on a missing file.
	static FEchoPlayerSettings LoadFromFile();

	// Save to the settings file. False when the write fails.
	bool SaveToFile() const;
};

// Difficulty name mapping (menus.py DIFFICULTIES <->
// EEchoDifficultyMode). "standard" is the alias for Normal.
namespace EchoSettings
{
	// "story" / "standard" / "hard" for a mode; "standard" for
	// anything unrecognised (the Python from_dict keeps the
	// default on an unknown value).
	FString DifficultyToString(EEchoDifficultyMode Mode);

	// The mode for a Python difficulty string; Normal for an
	// unknown string (the Python keeps its default then).
	EEchoDifficultyMode DifficultyFromString(const FString& Name);
}
