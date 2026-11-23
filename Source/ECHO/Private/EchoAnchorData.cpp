// Anchor data for ECHO (Unreal 5.8).
//
// GENERATED FILE — do not hand-edit. Regenerate with:
//   python3 Kit/tools/gen_anchor_data.py
// Mirrors the Python directors: 54 anchors + 6 fixed points
// (time_travel.py ANCHORS + FIXED_POINTS).

#include "EchoAnchorData.h"

const TMap<FName, FEchoAnchorSpec>& FEchoAnchorData::GetAnchors()
{
	static TMap<FName, FEchoAnchorSpec> Anchors = BuildAnchors();
	return Anchors;
}

const FEchoAnchorSpec* FEchoAnchorData::FindAnchor(FName AnchorId)
{
	return GetAnchors().Find(AnchorId);
}

const TArray<FName>& FEchoAnchorData::GetFixedPoints()
{
	static TArray<FName> FixedPoints = BuildFixedPoints();
	return FixedPoints;
}

bool FEchoAnchorData::IsFixedPoint(FName Point)
{
	return GetFixedPoints().Contains(Point);
}

TMap<FName, FEchoAnchorSpec> FEchoAnchorData::BuildAnchors()
{
	TMap<FName, FEchoAnchorSpec> Anchors;
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("A1"));
		Anchor.Name = FString(TEXT("2008, the alley and the bodega block"));
		Anchor.Date = FString(TEXT("Jan 22, 2008"));
		Anchor.MapName = FName(TEXT("L_Trial1_Riverside2008"));
		Anchor.Chapter = FName(TEXT("6"));
		Anchor.UnlockedBy = FName(TEXT("6"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("A10"));
		Anchor.Name = FString(TEXT("1990s Family"));
		Anchor.Date = FString(TEXT("1990s"));
		Anchor.MapName = FName(TEXT("L_Trial6_Family1990s"));
		Anchor.Chapter = FName(TEXT("T6+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("A11"));
		Anchor.Name = FString(TEXT("City Hall"));
		Anchor.Date = FString(TEXT("1980s"));
		Anchor.MapName = FName(TEXT("L_Trial7_CityHall"));
		Anchor.Chapter = FName(TEXT("T7+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("A2"));
		Anchor.Name = FString(TEXT("2010, the bodega robbery day"));
		Anchor.Date = FString(TEXT("Jan 22, 2010"));
		Anchor.MapName = FName(TEXT("L_Anchor_Bodega2010"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("A3"));
		Anchor.Name = FString(TEXT("The night of Isabella's robbery"));
		Anchor.Date = FString(TEXT("year unstated"));
		Anchor.MapName = FName(TEXT("L_Anchor_RobberyNight"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("A4"));
		Anchor.Name = FString(TEXT("Early-1900s Chicago"));
		Anchor.Date = FString(TEXT("early 1900s"));
		Anchor.MapName = FName(TEXT("L_Anchor_Chicago1900s"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("A5"));
		Anchor.Name = FString(TEXT("1989 Miami"));
		Anchor.Date = FString(TEXT("Jan 3, 1989"));
		Anchor.MapName = FName(TEXT("L_Miami1989"));
		Anchor.Chapter = FName(TEXT("18"));
		Anchor.UnlockedBy = FName(TEXT("17"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("A6"));
		Anchor.Name = FString(TEXT("1978 Riverside"));
		Anchor.Date = FString(TEXT("1978"));
		Anchor.MapName = FName(TEXT("L_Trial2_Riverside1978"));
		Anchor.Chapter = FName(TEXT("6b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("A7"));
		Anchor.Name = FString(TEXT("1990s Midtown"));
		Anchor.Date = FString(TEXT("1990s"));
		Anchor.MapName = FName(TEXT("L_Trial3_Midtown1990s"));
		Anchor.Chapter = FName(TEXT("6c+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("A8"));
		Anchor.Name = FString(TEXT("1960s Elevated"));
		Anchor.Date = FString(TEXT("1960s"));
		Anchor.MapName = FName(TEXT("L_Trial4_Elevated1960s"));
		Anchor.Chapter = FName(TEXT("T4+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("A9"));
		Anchor.Name = FString(TEXT("1980s Courthouse"));
		Anchor.Date = FString(TEXT("1980s"));
		Anchor.MapName = FName(TEXT("L_Trial5_Courthouse1980s"));
		Anchor.Chapter = FName(TEXT("T5+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H1"));
		Anchor.Name = FString(TEXT("105 CE, Luoyang — Cai Lun and paper"));
		Anchor.Date = FString(TEXT("105 CE"));
		Anchor.MapName = FName(TEXT("L_Historic_China105"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H10"));
		Anchor.Name = FString(TEXT("1936, Cambridge — Alan Turing"));
		Anchor.Date = FString(TEXT("1936"));
		Anchor.MapName = FName(TEXT("L_Historic_Cambridge1936"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H11"));
		Anchor.Name = FString(TEXT("1455, Mainz — Johannes Gutenberg"));
		Anchor.Date = FString(TEXT("1455"));
		Anchor.MapName = FName(TEXT("L_Historic_Mainz1455"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H12"));
		Anchor.Name = FString(TEXT("1633, Rome — Galileo Galilei"));
		Anchor.Date = FString(TEXT("1633"));
		Anchor.MapName = FName(TEXT("L_Historic_Rome1633"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H13"));
		Anchor.Name = FString(TEXT("1854, Scutari — Florence Nightingale"));
		Anchor.Date = FString(TEXT("1854"));
		Anchor.MapName = FName(TEXT("L_Historic_Scutari1854"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H14"));
		Anchor.Name = FString(TEXT("1955, Montgomery — Rosa Parks"));
		Anchor.Date = FString(TEXT("1955"));
		Anchor.MapName = FName(TEXT("L_Historic_Montgomery1955"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H15"));
		Anchor.Name = FString(TEXT("1962, Langley — Katherine Johnson"));
		Anchor.Date = FString(TEXT("1962"));
		Anchor.MapName = FName(TEXT("L_Historic_Langley1962"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H16"));
		Anchor.Name = FString(TEXT("1609, Prague — Johannes Kepler"));
		Anchor.Date = FString(TEXT("1609"));
		Anchor.MapName = FName(TEXT("L_Historic_Prague1609"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H17"));
		Anchor.Name = FString(TEXT("1823, Lyme Regis — Mary Anning"));
		Anchor.Date = FString(TEXT("1823"));
		Anchor.MapName = FName(TEXT("L_Historic_Lyme1823"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H18"));
		Anchor.Name = FString(TEXT("1859, Down House — Charles Darwin"));
		Anchor.Date = FString(TEXT("1859"));
		Anchor.MapName = FName(TEXT("L_Historic_Downe1859"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H19"));
		Anchor.Name = FString(TEXT("1687, Cambridge — Isaac Newton"));
		Anchor.Date = FString(TEXT("1687"));
		Anchor.MapName = FName(TEXT("L_Historic_Cambridge1687"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H2"));
		Anchor.Name = FString(TEXT("1478, Florence — Lorenzo de' Medici"));
		Anchor.Date = FString(TEXT("1478"));
		Anchor.MapName = FName(TEXT("L_Historic_Florence1478"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H20"));
		Anchor.Name = FString(TEXT("1863, Combahee River — Harriet Tubman"));
		Anchor.Date = FString(TEXT("1863"));
		Anchor.MapName = FName(TEXT("L_Historic_Combahee1863"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H21"));
		Anchor.Name = FString(TEXT("1543, Frombork — Nicolaus Copernicus"));
		Anchor.Date = FString(TEXT("1543"));
		Anchor.MapName = FName(TEXT("L_Historic_Frombork1543"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H22"));
		Anchor.Name = FString(TEXT("1865, Brno — Gregor Mendel"));
		Anchor.Date = FString(TEXT("1865"));
		Anchor.MapName = FName(TEXT("L_Historic_Brno1865"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H23"));
		Anchor.Name = FString(TEXT("1885, Paris — Louis Pasteur"));
		Anchor.Date = FString(TEXT("1885"));
		Anchor.MapName = FName(TEXT("L_Historic_Paris1885"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H24"));
		Anchor.Name = FString(TEXT("1960, Gombe — Jane Goodall"));
		Anchor.Date = FString(TEXT("1960"));
		Anchor.MapName = FName(TEXT("L_Historic_Gombe1960"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H25"));
		Anchor.Name = FString(TEXT("1962, Silver Spring — Rachel Carson"));
		Anchor.Date = FString(TEXT("1962"));
		Anchor.MapName = FName(TEXT("L_Historic_SilverSpring1962"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H26"));
		Anchor.Name = FString(TEXT("c. 300 BCE, Alexandria — Euclid"));
		Anchor.Date = FString(TEXT("c. 300 BCE"));
		Anchor.MapName = FName(TEXT("L_Historic_Alexandria300"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H27"));
		Anchor.Name = FString(TEXT("c. 530 BCE, Croton — Pythagoras"));
		Anchor.Date = FString(TEXT("c. 530 BCE"));
		Anchor.MapName = FName(TEXT("L_Historic_Croton530"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H28"));
		Anchor.Name = FString(TEXT("1928, London — Alexander Fleming"));
		Anchor.Date = FString(TEXT("1928"));
		Anchor.MapName = FName(TEXT("L_Historic_London1928"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H29"));
		Anchor.Name = FString(TEXT("1955, Pittsburgh — Jonas Salk"));
		Anchor.Date = FString(TEXT("1955"));
		Anchor.MapName = FName(TEXT("L_Historic_Pittsburgh1955"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H3"));
		Anchor.Name = FString(TEXT("1867, Kyoto — Sakamoto Ryoma"));
		Anchor.Date = FString(TEXT("1867"));
		Anchor.MapName = FName(TEXT("L_Historic_Kyoto1867"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H30"));
		Anchor.Name = FString(TEXT("1953, London — Rosalind Franklin"));
		Anchor.Date = FString(TEXT("1953"));
		Anchor.MapName = FName(TEXT("L_Historic_London1953"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H31"));
		Anchor.Name = FString(TEXT("1876, Boston — Alexander Graham Bell"));
		Anchor.Date = FString(TEXT("1876"));
		Anchor.MapName = FName(TEXT("L_Historic_Boston1876"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H32"));
		Anchor.Name = FString(TEXT("1879, Menlo Park — Thomas Edison"));
		Anchor.Date = FString(TEXT("1879"));
		Anchor.MapName = FName(TEXT("L_Historic_MenloPark1879"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H33"));
		Anchor.Name = FString(TEXT("1903, Kitty Hawk — Wilbur and Orville Wright"));
		Anchor.Date = FString(TEXT("1903"));
		Anchor.MapName = FName(TEXT("L_Historic_KittyHawk1903"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H34"));
		Anchor.Name = FString(TEXT("1932, Harbour Grace — Amelia Earhart"));
		Anchor.Date = FString(TEXT("1932"));
		Anchor.MapName = FName(TEXT("L_Historic_HarbourGrace1932"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H35"));
		Anchor.Name = FString(TEXT("1969, the Moon — Neil Armstrong"));
		Anchor.Date = FString(TEXT("1969"));
		Anchor.MapName = FName(TEXT("L_Historic_Moon1969"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H36"));
		Anchor.Name = FString(TEXT("1888, New York — Nikola Tesla"));
		Anchor.Date = FString(TEXT("1888"));
		Anchor.MapName = FName(TEXT("L_Historic_NewYork1888"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H37"));
		Anchor.Name = FString(TEXT("1837, London — Charles Babbage"));
		Anchor.Date = FString(TEXT("1837"));
		Anchor.MapName = FName(TEXT("L_Historic_London1837"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H38"));
		Anchor.Name = FString(TEXT("1952, Philadelphia — Grace Hopper"));
		Anchor.Date = FString(TEXT("1952"));
		Anchor.MapName = FName(TEXT("L_Historic_Philadelphia1952"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H39"));
		Anchor.Name = FString(TEXT("1829, Paris — Louis Braille"));
		Anchor.Date = FString(TEXT("1829"));
		Anchor.MapName = FName(TEXT("L_Historic_Paris1829"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H4"));
		Anchor.Name = FString(TEXT("c. 2650 BCE, Saqqara — Imhotep"));
		Anchor.Date = FString(TEXT("c. 2650 BCE"));
		Anchor.MapName = FName(TEXT("L_Historic_Egypt2650"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H40"));
		Anchor.Name = FString(TEXT("1983, Cape Canaveral — Sally Ride"));
		Anchor.Date = FString(TEXT("1983"));
		Anchor.MapName = FName(TEXT("L_Historic_Canaveral1983"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H5"));
		Anchor.Name = FString(TEXT("212 BCE, Syracuse — Archimedes"));
		Anchor.Date = FString(TEXT("212 BCE"));
		Anchor.MapName = FName(TEXT("L_Historic_Syracuse212"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H6"));
		Anchor.Name = FString(TEXT("415 CE, Alexandria — Hypatia"));
		Anchor.Date = FString(TEXT("415 CE"));
		Anchor.MapName = FName(TEXT("L_Historic_Alexandria415"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H7"));
		Anchor.Name = FString(TEXT("1503, Florence — Leonardo da Vinci"));
		Anchor.Date = FString(TEXT("1503"));
		Anchor.MapName = FName(TEXT("L_Historic_Florence1503"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H8"));
		Anchor.Name = FString(TEXT("1843, London — Ada Lovelace"));
		Anchor.Date = FString(TEXT("1843"));
		Anchor.MapName = FName(TEXT("L_Historic_London1843"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("H9"));
		Anchor.Name = FString(TEXT("1898, Paris — Marie Curie"));
		Anchor.Date = FString(TEXT("1898"));
		Anchor.MapName = FName(TEXT("L_Historic_Paris1898"));
		Anchor.Chapter = FName(TEXT("13b+"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("R1"));
		Anchor.Name = FString(TEXT("Tang dynasty Chang'an"));
		Anchor.Date = FString(TEXT("8th century"));
		Anchor.MapName = FName(TEXT("L_Anchor_Changan"));
		Anchor.Chapter = FName(TEXT("R1"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("R2"));
		Anchor.Name = FString(TEXT("Mongolia, the steppe"));
		Anchor.Date = FString(TEXT("1100s"));
		Anchor.MapName = FName(TEXT("L_Anchor_Steppe"));
		Anchor.Chapter = FName(TEXT("R2"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	{
		FEchoAnchorSpec Anchor;
		Anchor.AnchorId = FName(TEXT("R3"));
		Anchor.Name = FString(TEXT("Early-1900s Chicago (the neighbour boy)"));
		Anchor.Date = FString(TEXT("early 1900s"));
		Anchor.MapName = FName(TEXT("L_Anchor_Chicago1900s"));
		Anchor.Chapter = FName(TEXT("R3"));
		Anchor.UnlockedBy = FName(TEXT("13b"));
		Anchors.Add(Anchor.AnchorId, Anchor);
	}
	return Anchors;
}

TArray<FName> FEchoAnchorData::BuildFixedPoints()
{
	TArray<FName> FixedPoints;
	FixedPoints.Add(FName(TEXT("isabella_death")));
	FixedPoints.Add(FName(TEXT("cortaz_death")));
	FixedPoints.Add(FName(TEXT("capone_erasure")));
	FixedPoints.Add(FName(TEXT("khan_erasure")));
	FixedPoints.Add(FName(TEXT("ava_death")));
	FixedPoints.Add(FName(TEXT("rivers_suicide")));
	return FixedPoints;
}
