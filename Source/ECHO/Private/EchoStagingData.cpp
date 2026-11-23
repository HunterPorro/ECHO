// Staging data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_staging_data.py
// See the header for the source of truth and the
// staged order.

#include "EchoStagingData.h"

const TArray<FEchoStagedMap>& FEchoStagingData::GetStagedMaps()
{
	static TArray<FEchoStagedMap> Staged = BuildStagedMaps();
	return Staged;
}

int32 FEchoStagingData::GetStagedMapCount()
{
	return GetStagedMaps().Num();
}

bool FEchoStagingData::IsStagedMap(FName MapName)
{
	for (const FEchoStagedMap& Entry : GetStagedMaps())
	{
		if (Entry.MapName == MapName)
		{
			return true;
		}
	}
	return false;
}

FString FEchoStagingData::GetStagedMapSources(FName MapName)
{
	for (const FEchoStagedMap& Entry : GetStagedMaps())
	{
		if (Entry.MapName == MapName)
		{
			return Entry.Sources;
		}
	}
	return FString();
}

TArray<FEchoStagedMap> FEchoStagingData::BuildStagedMaps()
{
	TArray<FEchoStagedMap> Staged;
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Prologue_Gala"));
		Entry.Sources = FString(TEXT("campaign,chapter,cinematic,collectible,hub,intro"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Intro_Funeral"));
		Entry.Sources = FString(TEXT("campaign,chapter,cinematic,intro"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Intro_KillersHouse"));
		Entry.Sources = FString(TEXT("campaign,chapter,intro"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Intro_Lab"));
		Entry.Sources = FString(TEXT("campaign,chapter,hub,intro,setpiece"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Intro_RiversHome"));
		Entry.Sources = FString(TEXT("campaign,chapter,cinematic,encounter,intro"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Trial1_Riverside2008"));
		Entry.Sources = FString(TEXT("anchor,campaign,chapter,cinematic,collectible,intro,setpiece,trials"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Trial2_Riverside1978"));
		Entry.Sources = FString(TEXT("anchor,campaign,chapter,cinematic,collectible,encounter,trials"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Trial3_Midtown1990s"));
		Entry.Sources = FString(TEXT("anchor,campaign,chapter,collectible,encounter,trials"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Trial4_Elevated1960s"));
		Entry.Sources = FString(TEXT("anchor,campaign,chapter,encounter,trials"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Trial5_Courthouse1980s"));
		Entry.Sources = FString(TEXT("anchor,campaign,chapter,encounter,setpiece,trials"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Trial6_Family1990s"));
		Entry.Sources = FString(TEXT("anchor,campaign,chapter,encounter,trials"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Trial7_CityHall"));
		Entry.Sources = FString(TEXT("anchor,campaign,chapter,encounter,trials"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Josh_Campus"));
		Entry.Sources = FString(TEXT("campaign,chapter,cinematic,collectible,encounter,hub,setpiece,trials"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Josh_FAR"));
		Entry.Sources = FString(TEXT("anchor-chapter,anchor-return,campaign,chapter,cinematic,collectible,encounter,historic,hub,setpiece,trials"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Josh_Riverside"));
		Entry.Sources = FString(TEXT("campaign,chapter,cinematic,collectible,encounter,epilogue,hub,setpiece,trials"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Josh_Sewers"));
		Entry.Sources = FString(TEXT("campaign,chapter,cinematic,collectible,encounter,hub"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Miami1989"));
		Entry.Sources = FString(TEXT("anchor,campaign,chapter,cinematic,collectible,encounter,hub"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Rivers_Office"));
		Entry.Sources = FString(TEXT("cinematic,hub,setpiece"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Hub_Lakemont"));
		Entry.Sources = FString(TEXT("campaign,cinematic,collectible,encounter,setpiece,trials"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Riverside_Ripple"));
		Entry.Sources = FString(TEXT("cinematic"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Anchor_Bodega2010"));
		Entry.Sources = FString(TEXT("anchor,anchor-chapter,collectible"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Anchor_Changan"));
		Entry.Sources = FString(TEXT("anchor"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Anchor_Chicago1900s"));
		Entry.Sources = FString(TEXT("anchor,anchor-chapter,collectible,encounter"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Anchor_RobberyNight"));
		Entry.Sources = FString(TEXT("anchor,anchor-chapter,collectible,hub"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Anchor_Steppe"));
		Entry.Sources = FString(TEXT("anchor"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_Alexandria300"));
		Entry.Sources = FString(TEXT("anchor,cinematic,collectible,encounter,historic,setpiece"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_Alexandria415"));
		Entry.Sources = FString(TEXT("anchor,collectible,historic"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_Boston1876"));
		Entry.Sources = FString(TEXT("anchor,cinematic,collectible,encounter,historic"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_Brno1865"));
		Entry.Sources = FString(TEXT("anchor,cinematic,collectible,encounter,historic"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_Cambridge1687"));
		Entry.Sources = FString(TEXT("anchor,collectible,historic"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_Cambridge1936"));
		Entry.Sources = FString(TEXT("anchor,collectible,historic"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_Canaveral1983"));
		Entry.Sources = FString(TEXT("anchor,collectible,historic"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_China105"));
		Entry.Sources = FString(TEXT("anchor,collectible,historic"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_Combahee1863"));
		Entry.Sources = FString(TEXT("anchor,collectible,historic"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_Croton530"));
		Entry.Sources = FString(TEXT("anchor,collectible,encounter,historic"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_Downe1859"));
		Entry.Sources = FString(TEXT("anchor,collectible,historic"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_Egypt2650"));
		Entry.Sources = FString(TEXT("anchor,collectible,historic"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_Florence1478"));
		Entry.Sources = FString(TEXT("anchor,collectible,historic"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_Florence1503"));
		Entry.Sources = FString(TEXT("anchor,collectible,historic"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_Frombork1543"));
		Entry.Sources = FString(TEXT("anchor,cinematic,collectible,encounter,historic"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_Gombe1960"));
		Entry.Sources = FString(TEXT("anchor,cinematic,collectible,encounter,historic,setpiece"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_HarbourGrace1932"));
		Entry.Sources = FString(TEXT("anchor,cinematic,collectible,encounter,historic"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_KittyHawk1903"));
		Entry.Sources = FString(TEXT("anchor,cinematic,collectible,encounter,historic,setpiece"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_Kyoto1867"));
		Entry.Sources = FString(TEXT("anchor,collectible,encounter,historic"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_Langley1962"));
		Entry.Sources = FString(TEXT("anchor,collectible,historic"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_London1837"));
		Entry.Sources = FString(TEXT("anchor,collectible,historic"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_London1843"));
		Entry.Sources = FString(TEXT("anchor,collectible,historic"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_London1928"));
		Entry.Sources = FString(TEXT("anchor,collectible,encounter,historic"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_London1953"));
		Entry.Sources = FString(TEXT("anchor,collectible,encounter,historic"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_Lyme1823"));
		Entry.Sources = FString(TEXT("anchor,collectible,historic"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_Mainz1455"));
		Entry.Sources = FString(TEXT("anchor,collectible,historic"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_MenloPark1879"));
		Entry.Sources = FString(TEXT("anchor,cinematic,collectible,encounter,historic"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_Montgomery1955"));
		Entry.Sources = FString(TEXT("anchor,collectible,historic"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_Moon1969"));
		Entry.Sources = FString(TEXT("anchor,cinematic,collectible,encounter,historic,setpiece"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_NewYork1888"));
		Entry.Sources = FString(TEXT("anchor,collectible,historic"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_Paris1829"));
		Entry.Sources = FString(TEXT("anchor,collectible,historic"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_Paris1885"));
		Entry.Sources = FString(TEXT("anchor,cinematic,collectible,encounter,historic"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_Paris1898"));
		Entry.Sources = FString(TEXT("anchor,collectible,historic"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_Philadelphia1952"));
		Entry.Sources = FString(TEXT("anchor,collectible,historic"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_Pittsburgh1955"));
		Entry.Sources = FString(TEXT("anchor,collectible,encounter,historic"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_Prague1609"));
		Entry.Sources = FString(TEXT("anchor,collectible,historic"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_Rome1633"));
		Entry.Sources = FString(TEXT("anchor,collectible,historic"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_Scutari1854"));
		Entry.Sources = FString(TEXT("anchor,collectible,historic"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_SilverSpring1962"));
		Entry.Sources = FString(TEXT("anchor,cinematic,collectible,encounter,historic"));
		Staged.Add(Entry);
	}
	{
		FEchoStagedMap Entry;
		Entry.MapName = FName(TEXT("L_Historic_Syracuse212"));
		Entry.Sources = FString(TEXT("anchor,collectible,historic"));
		Staged.Add(Entry);
	}
	return Staged;
}
