// Weapon actor — implementation.

#include "EchoWeapon.h"
#include "Components/StaticMeshComponent.h"

AEchoWeapon::AEchoWeapon()
{
	PrimaryActorTick.bCanEverTick = false;

	// The mesh is the root: no mesh asset assigned yet means an
	// invisible weapon, which is fine — the weapon still functions.
	WeaponMesh = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("WeaponMesh"));
	SetRootComponent(WeaponMesh);
}

const TMap<FName, FEchoWeaponData>& AEchoWeapon::GetWeaponRegistry()
{
	static TMap<FName, FEchoWeaponData> Registry = BuildWeaponRegistry();
	return Registry;
}

bool AEchoWeapon::FindWeaponData(FName WeaponId, FEchoWeaponData& OutData)
{
	const FEchoWeaponData* Found = GetWeaponRegistry().Find(WeaponId);
	if (!Found)
	{
		UE_LOG(LogTemp, Error, TEXT("AEchoWeapon: unknown weapon id '%s' — check weapons.py."),
			*WeaponId.ToString());
		return false;
	}
	OutData = *Found;
	return true;
}

void AEchoWeapon::InitializeFromData(const FEchoWeaponData& Data)
{
	WeaponData = Data;
	CurrentAmmo = Data.MagazineSize;
	// Per-kind default fire interval. The Python directors have no
	// swing/fire rate per weapon, so this is a design value, not a
	// mirror — editable afterwards for tuning.
	switch (Data.Kind)
	{
	case EEchoWeaponKind::Melee:
		FireIntervalSeconds = 0.6f;
		break;
	case EEchoWeaponKind::Tool:
		FireIntervalSeconds = 1.0f;
		break;
	case EEchoWeaponKind::Firearm:
	default:
		FireIntervalSeconds = 0.25f;
		break;
	}
	bNonLethalMode = false;
}

bool AEchoWeapon::IsMelee() const
{
	return WeaponData.Kind == EEchoWeaponKind::Melee;
}

bool AEchoWeapon::IsTool() const
{
	return WeaponData.Kind == EEchoWeaponKind::Tool;
}

bool AEchoWeapon::IsFirearm() const
{
	return WeaponData.Kind == EEchoWeaponKind::Firearm;
}

bool AEchoWeapon::CanFire() const
{
	// Tools and melee never run out of uses; a firearm needs ammo.
	if (WeaponData.Kind != EEchoWeaponKind::Firearm)
	{
		return true;
	}
	return CurrentAmmo > 0;
}

bool AEchoWeapon::Fire()
{
	if (!CanFire())
	{
		return false;
	}
	if (WeaponData.MagazineSize >= 0)
	{
		CurrentAmmo = FMath::Max(0, CurrentAmmo - 1);
	}
	return true;
}

void AEchoWeapon::Reload(EEchoDifficultyMode Difficulty)
{
	CurrentAmmo = GetEffectiveMagazine(Difficulty);
}

int32 AEchoWeapon::GetEffectiveMagazine(EEchoDifficultyMode Difficulty) const
{
	return FEchoDifficulty::GetEffectiveAmmo(Difficulty, WeaponData.MagazineSize);
}

bool AEchoWeapon::SetNonLethalMode(bool bEnabled)
{
	if (bEnabled && !SupportsNonLethal())
	{
		UE_LOG(LogTemp, Warning,
			TEXT("AEchoWeapon: '%s' is a firearm and cannot be used non-lethally — staying lethal."),
			*WeaponData.WeaponId.ToString());
		return false;
	}
	bNonLethalMode = bEnabled;
	return true;
}

bool AEchoWeapon::SupportsNonLethal() const
{
	return WeaponData.bSupportsNonLethal;
}

TMap<FName, FEchoWeaponData> AEchoWeapon::BuildWeaponRegistry()
{
	// weapons.py WEAPONS, verbatim: label, kind, damage, range (cm),
	// ammo (None = -1 infinite), shooter profile, unlock beat.
	// Non-lethal support: firearms never, melee and tools always.
	TMap<FName, FEchoWeaponData> Registry;

	{
		FEchoWeaponData Data;
		Data.WeaponId = FName(TEXT("josh_pistol"));
		Data.Label = TEXT("Josh's pistol");
		Data.Kind = EEchoWeaponKind::Firearm;
		Data.Damage = 34.0f;
		Data.RangeCm = 1200.0f;
		Data.MagazineSize = 6;
		Data.ShooterProfile = FName(TEXT("josh"));
		Data.UnlockBeat = FName(TEXT("J08.1"));
		Data.bSupportsNonLethal = false;
		Registry.Add(Data.WeaponId, Data);
	}
	{
		FEchoWeaponData Data;
		Data.WeaponId = FName(TEXT("squad_rifle"));
		Data.Label = TEXT("Death Squad rifle");
		Data.Kind = EEchoWeaponKind::Firearm;
		Data.Damage = 50.0f;
		Data.RangeCm = 2400.0f;
		Data.MagazineSize = 30;
		Data.ShooterProfile = FName(TEXT("squad"));
		Data.UnlockBeat = FName(TEXT("J08.1"));
		Data.bSupportsNonLethal = false;
		Registry.Add(Data.WeaponId, Data);
	}
	{
		FEchoWeaponData Data;
		Data.WeaponId = FName(TEXT("rivers_pistol"));
		Data.Label = TEXT("Rivers' pistol");
		Data.Kind = EEchoWeaponKind::Firearm;
		Data.Damage = 50.0f;
		Data.RangeCm = 1200.0f;
		Data.MagazineSize = 6;
		Data.ShooterProfile = FName(TEXT("rivers"));
		Data.UnlockBeat = FName(TEXT("J08.7"));
		Data.bSupportsNonLethal = false;
		Registry.Add(Data.WeaponId, Data);
	}
	{
		FEchoWeaponData Data;
		Data.WeaponId = FName(TEXT("far_rifle"));
		Data.Label = TEXT("FAR rifle");
		Data.Kind = EEchoWeaponKind::Firearm;
		Data.Damage = 40.0f;
		Data.RangeCm = 2400.0f;
		Data.MagazineSize = 12;
		Data.ShooterProfile = FName(TEXT("josh"));
		Data.UnlockBeat = FName(TEXT("J13.1a"));
		Data.bSupportsNonLethal = false;
		Registry.Add(Data.WeaponId, Data);
	}
	{
		FEchoWeaponData Data;
		Data.WeaponId = FName(TEXT("flare_gun"));
		Data.Label = TEXT("Flare gun");
		Data.Kind = EEchoWeaponKind::Tool;
		Data.Damage = 0.0f;
		Data.RangeCm = 1500.0f;
		Data.MagazineSize = 3;
		Data.ShooterProfile = FName(TEXT("josh"));
		Data.UnlockBeat = FName(TEXT("J09.4"));
		Data.bSupportsNonLethal = true;
		Registry.Add(Data.WeaponId, Data);
	}
	{
		FEchoWeaponData Data;
		Data.WeaponId = FName(TEXT("crowbar"));
		Data.Label = TEXT("Crowbar");
		Data.Kind = EEchoWeaponKind::Melee;
		Data.Damage = 30.0f;
		Data.RangeCm = 150.0f;
		Data.MagazineSize = -1;
		Data.ShooterProfile = FName(TEXT("josh"));
		Data.UnlockBeat = FName(TEXT("J11.2"));
		Data.bSupportsNonLethal = true;
		Registry.Add(Data.WeaponId, Data);
	}
	{
		FEchoWeaponData Data;
		Data.WeaponId = FName(TEXT("smoke_canister"));
		Data.Label = TEXT("Smoke canister");
		Data.Kind = EEchoWeaponKind::Tool;
		Data.Damage = 0.0f;
		Data.RangeCm = 800.0f;
		Data.MagazineSize = 2;
		Data.ShooterProfile = FName(TEXT("josh"));
		Data.UnlockBeat = FName(TEXT("J13.2"));
		Data.bSupportsNonLethal = true;
		Registry.Add(Data.WeaponId, Data);
	}
	{
		FEchoWeaponData Data;
		Data.WeaponId = FName(TEXT("squad_pistol"));
		Data.Label = TEXT("Death Squad pistol");
		Data.Kind = EEchoWeaponKind::Firearm;
		Data.Damage = 45.0f;
		Data.RangeCm = 1500.0f;
		Data.MagazineSize = 8;
		Data.ShooterProfile = FName(TEXT("josh"));
		Data.UnlockBeat = FName(TEXT("J14.4"));
		Data.bSupportsNonLethal = false;
		Registry.Add(Data.WeaponId, Data);
	}
	{
		FEchoWeaponData Data;
		Data.WeaponId = FName(TEXT("flashlight"));
		Data.Label = TEXT("Flashlight");
		Data.Kind = EEchoWeaponKind::Tool;
		Data.Damage = 0.0f;
		Data.RangeCm = 1000.0f;
		Data.MagazineSize = -1;
		Data.ShooterProfile = FName(TEXT("josh"));
		Data.UnlockBeat = FName(TEXT("J07.2"));
		Data.bSupportsNonLethal = true;
		Registry.Add(Data.WeaponId, Data);
	}
	{
		FEchoWeaponData Data;
		Data.WeaponId = FName(TEXT("squad_knife"));
		Data.Label = TEXT("Death Squad knife");
		Data.Kind = EEchoWeaponKind::Melee;
		Data.Damage = 25.0f;
		Data.RangeCm = 150.0f;
		Data.MagazineSize = -1;
		Data.ShooterProfile = FName(TEXT("josh"));
		Data.UnlockBeat = FName(TEXT("J13B.1"));
		Data.bSupportsNonLethal = true;
		Registry.Add(Data.WeaponId, Data);
	}
	{
		FEchoWeaponData Data;
		Data.WeaponId = FName(TEXT("binoculars"));
		Data.Label = TEXT("Binoculars");
		Data.Kind = EEchoWeaponKind::Tool;
		Data.Damage = 0.0f;
		Data.RangeCm = 3000.0f;
		Data.MagazineSize = -1;
		Data.ShooterProfile = FName(TEXT("josh"));
		Data.UnlockBeat = FName(TEXT("J18.2"));
		Data.bSupportsNonLethal = true;
		Registry.Add(Data.WeaponId, Data);
	}
	{
		FEchoWeaponData Data;
		Data.WeaponId = FName(TEXT("far_shotgun"));
		Data.Label = TEXT("FAR shotgun");
		Data.Kind = EEchoWeaponKind::Firearm;
		Data.Damage = 55.0f;
		Data.RangeCm = 600.0f;
		Data.MagazineSize = 4;
		Data.ShooterProfile = FName(TEXT("josh"));
		Data.UnlockBeat = FName(TEXT("J14.1"));
		Data.bSupportsNonLethal = false;
		Registry.Add(Data.WeaponId, Data);
	}
	{
		FEchoWeaponData Data;
		Data.WeaponId = FName(TEXT("lockpick_set"));
		Data.Label = TEXT("Lockpick set");
		Data.Kind = EEchoWeaponKind::Tool;
		Data.Damage = 0.0f;
		Data.RangeCm = 800.0f;
		Data.MagazineSize = -1;
		Data.ShooterProfile = FName(TEXT("josh"));
		Data.UnlockBeat = FName(TEXT("J11.1"));
		Data.bSupportsNonLethal = true;
		Registry.Add(Data.WeaponId, Data);
	}
	{
		FEchoWeaponData Data;
		Data.WeaponId = FName(TEXT("firemans_axe"));
		Data.Label = TEXT("Fireman's axe");
		Data.Kind = EEchoWeaponKind::Melee;
		Data.Damage = 35.0f;
		Data.RangeCm = 150.0f;
		Data.MagazineSize = -1;
		Data.ShooterProfile = FName(TEXT("josh"));
		Data.UnlockBeat = FName(TEXT("J07.3"));
		Data.bSupportsNonLethal = true;
		Registry.Add(Data.WeaponId, Data);
	}
	return Registry;
}
