// Shared combat types — implementation.

#include "EchoCombatTypes.h"
#include "Math/UnrealMathUtility.h"

FEchoDifficultyMultipliers FEchoDifficulty::GetMultipliers(EEchoDifficultyMode Mode)
{
	// difficulty.py DIFFICULTY_MODES, verbatim.
	FEchoDifficultyMultipliers Mult;
	switch (Mode)
	{
	case EEchoDifficultyMode::Story:
		Mult.EnemyHealth = 0.75f;
		Mult.EnemyDamage = 0.6f;
		Mult.DetectionRange = 0.8f;
		Mult.DetectionRate = 0.6f;
		Mult.Ammo = 2.0f;
		Mult.TimedSeconds = 1.5f;
		break;
	case EEchoDifficultyMode::Hard:
		Mult.EnemyHealth = 1.25f;
		Mult.EnemyDamage = 1.4f;
		Mult.DetectionRange = 1.1f;
		Mult.DetectionRate = 1.4f;
		Mult.Ammo = 0.75f;
		Mult.TimedSeconds = 0.75f;
		break;
	case EEchoDifficultyMode::Normal:
	default:
		break;
	}
	return Mult;
}

int32 FEchoDifficulty::GetEffectiveAmmo(EEchoDifficultyMode Mode, int32 BaseAmmo)
{
	// Infinite stays infinite; otherwise the Python floor: at least
	// 1 round, and int() truncation (C++ cast truncates toward zero
	// for positive values, same as Python int()).
	if (BaseAmmo < 0)
	{
		return -1;
	}
	const float Mult = GetMultipliers(Mode).Ammo;
	return FMath::Max(1, static_cast<int32>(BaseAmmo * Mult));
}

float FEchoDifficulty::GetEffectiveEnemyHealth(EEchoDifficultyMode Mode, float BaseHealth)
{
	// difficulty.py effective_enemy_health: round(base * mult).
	return static_cast<float>(FMath::RoundToInt(BaseHealth * GetMultipliers(Mode).EnemyHealth));
}

float FEchoDifficulty::GetEffectiveDetectionRange(EEchoDifficultyMode Mode, float BaseRange)
{
	return static_cast<float>(FMath::RoundToInt(BaseRange * GetMultipliers(Mode).DetectionRange));
}

float FEchoDifficulty::GetEffectiveSuspicionRate(EEchoDifficultyMode Mode, float BaseRate)
{
	return static_cast<float>(FMath::RoundToInt(BaseRate * GetMultipliers(Mode).DetectionRate));
}
