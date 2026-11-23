// Flicker data — implementation (generated).

#include "EchoFlickerData.h"

const TArray<FEchoFlickerPoint>& FEchoFlickerData::GetAllFlickers()
{
	static const TArray<FEchoFlickerPoint> Flickers = []
	{
		TArray<FEchoFlickerPoint> Points;
		Points.Reserve(125);
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_A2_Flicker1"));
			Point.AnchorId = FName(TEXT("A2"));
			Point.BeatId = FName(TEXT("A2B.3"));
			Point.Location = FVector(-1000, 300, 120.0);
			Point.Label = TEXT("The door, later tonight");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_A2_Flicker2"));
			Point.AnchorId = FName(TEXT("A2"));
			Point.BeatId = FName(TEXT("A2B.3"));
			Point.Location = FVector(-800, -300, 120.0);
			Point.Label = TEXT("The shelf, emptied");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_A2_Flicker3"));
			Point.AnchorId = FName(TEXT("A2"));
			Point.BeatId = FName(TEXT("A2B.3"));
			Point.Location = FVector(-500, 0, 120.0);
			Point.Label = TEXT("The counter, where he stood");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_A3_Flicker1"));
			Point.AnchorId = FName(TEXT("A3"));
			Point.BeatId = FName(TEXT("A3B.6b"));
			Point.Location = FVector(800, 400, 120.0);
			Point.Label = TEXT("The squad's radio, crackling");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_A3_Flicker2"));
			Point.AnchorId = FName(TEXT("A3"));
			Point.BeatId = FName(TEXT("A3B.6b"));
			Point.Location = FVector(-1200, 0, 120.0);
			Point.Label = TEXT("The getaway car, idling");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H1_Flicker1"));
			Point.AnchorId = FName(TEXT("H1"));
			Point.BeatId = FName(TEXT("H1B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("The bark, soaking");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H1_Flicker2"));
			Point.AnchorId = FName(TEXT("H1"));
			Point.BeatId = FName(TEXT("H1B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("The hemp, beaten");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H1_Flicker3"));
			Point.AnchorId = FName(TEXT("H1"));
			Point.BeatId = FName(TEXT("H1B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("The rag, pressed");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H10_Flicker1"));
			Point.AnchorId = FName(TEXT("H10"));
			Point.BeatId = FName(TEXT("H10B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("A table, of numbers");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H10_Flicker2"));
			Point.AnchorId = FName(TEXT("H10"));
			Point.BeatId = FName(TEXT("H10B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A tape, endless");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H10_Flicker3"));
			Point.AnchorId = FName(TEXT("H10"));
			Point.BeatId = FName(TEXT("H10B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("A question, written down");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H11_Flicker1"));
			Point.AnchorId = FName(TEXT("H11"));
			Point.BeatId = FName(TEXT("H11B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("A type case, of letters");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H11_Flicker2"));
			Point.AnchorId = FName(TEXT("H11"));
			Point.BeatId = FName(TEXT("H11B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A bottle, of ink");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H11_Flicker3"));
			Point.AnchorId = FName(TEXT("H11"));
			Point.BeatId = FName(TEXT("H11B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("A sheet, half-printed");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H12_Flicker1"));
			Point.AnchorId = FName(TEXT("H12"));
			Point.BeatId = FName(TEXT("H12B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("A telescope, on the table");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H12_Flicker2"));
			Point.AnchorId = FName(TEXT("H12"));
			Point.BeatId = FName(TEXT("H12B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A page, of the Dialogue");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H12_Flicker3"));
			Point.AnchorId = FName(TEXT("H12"));
			Point.BeatId = FName(TEXT("H12B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("A letter, from a friend");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H13_Flicker1"));
			Point.AnchorId = FName(TEXT("H13"));
			Point.BeatId = FName(TEXT("H13B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("A lamp, burning low");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H13_Flicker2"));
			Point.AnchorId = FName(TEXT("H13"));
			Point.BeatId = FName(TEXT("H13B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A chart, of the dead");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H13_Flicker3"));
			Point.AnchorId = FName(TEXT("H13"));
			Point.BeatId = FName(TEXT("H13B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("A bandage, clean");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H14_Flicker1"));
			Point.AnchorId = FName(TEXT("H14"));
			Point.BeatId = FName(TEXT("H14B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("A seat, by the window");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H14_Flicker2"));
			Point.AnchorId = FName(TEXT("H14"));
			Point.BeatId = FName(TEXT("H14B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A shopping bag, from the store");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H14_Flicker3"));
			Point.AnchorId = FName(TEXT("H14"));
			Point.BeatId = FName(TEXT("H14B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("A bus transfer, punched");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H15_Flicker1"));
			Point.AnchorId = FName(TEXT("H15"));
			Point.BeatId = FName(TEXT("H15B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("A slide rule, worn smooth");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H15_Flicker2"));
			Point.AnchorId = FName(TEXT("H15"));
			Point.BeatId = FName(TEXT("H15B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A trajectory, in pencil");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H15_Flicker3"));
			Point.AnchorId = FName(TEXT("H15"));
			Point.BeatId = FName(TEXT("H15B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("A coffee pot, cold");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H16_Flicker1"));
			Point.AnchorId = FName(TEXT("H16"));
			Point.BeatId = FName(TEXT("H16B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("A table, of Mars");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H16_Flicker2"));
			Point.AnchorId = FName(TEXT("H16"));
			Point.BeatId = FName(TEXT("H16B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A quill, worn down");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H16_Flicker3"));
			Point.AnchorId = FName(TEXT("H16"));
			Point.BeatId = FName(TEXT("H16B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("An ellipse, drawn in chalk");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H17_Flicker1"));
			Point.AnchorId = FName(TEXT("H17"));
			Point.BeatId = FName(TEXT("H17B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("A hammer, for the cliff");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H17_Flicker2"));
			Point.AnchorId = FName(TEXT("H17"));
			Point.BeatId = FName(TEXT("H17B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A long neck, in the rock");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H17_Flicker3"));
			Point.AnchorId = FName(TEXT("H17"));
			Point.BeatId = FName(TEXT("H17B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("A basket, of ammonites");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H18_Flicker1"));
			Point.AnchorId = FName(TEXT("H18"));
			Point.BeatId = FName(TEXT("H18B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("A finch, stuffed");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H18_Flicker2"));
			Point.AnchorId = FName(TEXT("H18"));
			Point.BeatId = FName(TEXT("H18B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A pigeon, cooing");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H18_Flicker3"));
			Point.AnchorId = FName(TEXT("H18"));
			Point.BeatId = FName(TEXT("H18B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("A manuscript, in piles");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H19_Flicker1"));
			Point.AnchorId = FName(TEXT("H19"));
			Point.BeatId = FName(TEXT("H19B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("An apple, on the desk");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H19_Flicker2"));
			Point.AnchorId = FName(TEXT("H19"));
			Point.BeatId = FName(TEXT("H19B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A prism, on the sill");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H19_Flicker3"));
			Point.AnchorId = FName(TEXT("H19"));
			Point.BeatId = FName(TEXT("H19B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("A letter, from Halley");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H2_Flicker1"));
			Point.AnchorId = FName(TEXT("H2"));
			Point.BeatId = FName(TEXT("H2B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("A dagger, under a cloak");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H2_Flicker2"));
			Point.AnchorId = FName(TEXT("H2"));
			Point.BeatId = FName(TEXT("H2B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A letter, naming the day");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H2_Flicker3"));
			Point.AnchorId = FName(TEXT("H2"));
			Point.BeatId = FName(TEXT("H2B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("A bell, that will not ring");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H20_Flicker1"));
			Point.AnchorId = FName(TEXT("H20"));
			Point.BeatId = FName(TEXT("H20B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("A lantern, shuttered");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H20_Flicker2"));
			Point.AnchorId = FName(TEXT("H20"));
			Point.BeatId = FName(TEXT("H20B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A tide chart, in pencil");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H20_Flicker3"));
			Point.AnchorId = FName(TEXT("H20"));
			Point.BeatId = FName(TEXT("H20B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("A song, low");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H21_Flicker1"));
			Point.AnchorId = FName(TEXT("H21"));
			Point.BeatId = FName(TEXT("H21B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("A manuscript, bound in leather");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H21_Flicker2"));
			Point.AnchorId = FName(TEXT("H21"));
			Point.BeatId = FName(TEXT("H21B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A brass astrolabe, worn smooth");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H21_Flicker3"));
			Point.AnchorId = FName(TEXT("H21"));
			Point.BeatId = FName(TEXT("H21B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("A diagram, the Sun at the centre");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H22_Flicker1"));
			Point.AnchorId = FName(TEXT("H22"));
			Point.BeatId = FName(TEXT("H22B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("A pea pod, split open");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H22_Flicker2"));
			Point.AnchorId = FName(TEXT("H22"));
			Point.BeatId = FName(TEXT("H22B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A notebook, full of tallies");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H22_Flicker3"));
			Point.AnchorId = FName(TEXT("H22"));
			Point.BeatId = FName(TEXT("H22B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("A ratio, 3 to 1, in pencil");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H23_Flicker1"));
			Point.AnchorId = FName(TEXT("H23"));
			Point.BeatId = FName(TEXT("H23B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("A flask, of weakened rabies");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H23_Flicker2"));
			Point.AnchorId = FName(TEXT("H23"));
			Point.BeatId = FName(TEXT("H23B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A rabbit, in a cage");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H23_Flicker3"));
			Point.AnchorId = FName(TEXT("H23"));
			Point.BeatId = FName(TEXT("H23B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("A needle, laid out for the morning");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H24_Flicker1"));
			Point.AnchorId = FName(TEXT("H24"));
			Point.BeatId = FName(TEXT("H24B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("A blade of grass, stripped");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H24_Flicker2"));
			Point.AnchorId = FName(TEXT("H24"));
			Point.BeatId = FName(TEXT("H24B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A termite mound, opened");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H24_Flicker3"));
			Point.AnchorId = FName(TEXT("H24"));
			Point.BeatId = FName(TEXT("H24B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("A notebook, of chimpanzee names");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H25_Flicker1"));
			Point.AnchorId = FName(TEXT("H25"));
			Point.BeatId = FName(TEXT("H25B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("A dead robin, on the lawn");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H25_Flicker2"));
			Point.AnchorId = FName(TEXT("H25"));
			Point.BeatId = FName(TEXT("H25B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A sprayer, of DDT");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H25_Flicker3"));
			Point.AnchorId = FName(TEXT("H25"));
			Point.BeatId = FName(TEXT("H25B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("A manuscript, of Silent Spring");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H26_Flicker1"));
			Point.AnchorId = FName(TEXT("H26"));
			Point.BeatId = FName(TEXT("H26B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("A straightedge, of bronze");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H26_Flicker2"));
			Point.AnchorId = FName(TEXT("H26"));
			Point.BeatId = FName(TEXT("H26B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A compass, of bronze");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H26_Flicker3"));
			Point.AnchorId = FName(TEXT("H26"));
			Point.BeatId = FName(TEXT("H26B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("A scroll, of the Elements");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H27_Flicker1"));
			Point.AnchorId = FName(TEXT("H27"));
			Point.BeatId = FName(TEXT("H27B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("A right triangle, in the sand");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H27_Flicker2"));
			Point.AnchorId = FName(TEXT("H27"));
			Point.BeatId = FName(TEXT("H27B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A lyre string, tuned");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H27_Flicker3"));
			Point.AnchorId = FName(TEXT("H27"));
			Point.BeatId = FName(TEXT("H27B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("Ten dots, the tetractys");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H28_Flicker1"));
			Point.AnchorId = FName(TEXT("H28"));
			Point.BeatId = FName(TEXT("H28B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("A petri dish, of staphylococcus");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H28_Flicker2"));
			Point.AnchorId = FName(TEXT("H28"));
			Point.BeatId = FName(TEXT("H28B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A blue-green mould, on the plate");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H28_Flicker3"));
			Point.AnchorId = FName(TEXT("H28"));
			Point.BeatId = FName(TEXT("H28B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("A clear ring, where nothing grows");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H29_Flicker1"));
			Point.AnchorId = FName(TEXT("H29"));
			Point.BeatId = FName(TEXT("H29B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("Three vials, of the three types");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H29_Flicker2"));
			Point.AnchorId = FName(TEXT("H29"));
			Point.BeatId = FName(TEXT("H29B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A field-trial ledger, of 1.8 million children");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H29_Flicker3"));
			Point.AnchorId = FName(TEXT("H29"));
			Point.BeatId = FName(TEXT("H29B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("A needle, and a consent form");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H3_Flicker1"));
			Point.AnchorId = FName(TEXT("H3"));
			Point.BeatId = FName(TEXT("H3B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("A sword, by the stairs");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H3_Flicker2"));
			Point.AnchorId = FName(TEXT("H3"));
			Point.BeatId = FName(TEXT("H3B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A letter, half-written");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H3_Flicker3"));
			Point.AnchorId = FName(TEXT("H3"));
			Point.BeatId = FName(TEXT("H3B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("A lantern, burning low");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H30_Flicker1"));
			Point.AnchorId = FName(TEXT("H30"));
			Point.BeatId = FName(TEXT("H30B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("An X-ray film, with an X");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H30_Flicker2"));
			Point.AnchorId = FName(TEXT("H30"));
			Point.BeatId = FName(TEXT("H30B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A camera, and a fibre of DNA");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H30_Flicker3"));
			Point.AnchorId = FName(TEXT("H30"));
			Point.BeatId = FName(TEXT("H30B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("A notebook, of measurements");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H31_Flicker1"));
			Point.AnchorId = FName(TEXT("H31"));
			Point.BeatId = FName(TEXT("H31B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("A liquid transmitter, of acid and wire");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H31_Flicker2"));
			Point.AnchorId = FName(TEXT("H31"));
			Point.BeatId = FName(TEXT("H31B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A receiver, pressed to an ear");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H31_Flicker3"));
			Point.AnchorId = FName(TEXT("H31"));
			Point.BeatId = FName(TEXT("H31B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("A notebook, open to March 10");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H32_Flicker1"));
			Point.AnchorId = FName(TEXT("H32"));
			Point.BeatId = FName(TEXT("H32B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("A glass bulb, sealed");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H32_Flicker2"));
			Point.AnchorId = FName(TEXT("H32"));
			Point.BeatId = FName(TEXT("H32B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A spool, of cotton thread");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H32_Flicker3"));
			Point.AnchorId = FName(TEXT("H32"));
			Point.BeatId = FName(TEXT("H32B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("A notebook, of two thousand tries");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H33_Flicker1"));
			Point.AnchorId = FName(TEXT("H33"));
			Point.BeatId = FName(TEXT("H33B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("A launching rail, of wood");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H33_Flicker2"));
			Point.AnchorId = FName(TEXT("H33"));
			Point.BeatId = FName(TEXT("H33B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A propeller, carved by hand");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H33_Flicker3"));
			Point.AnchorId = FName(TEXT("H33"));
			Point.BeatId = FName(TEXT("H33B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("A camera, on a tripod");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H34_Flicker1"));
			Point.AnchorId = FName(TEXT("H34"));
			Point.BeatId = FName(TEXT("H34B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("A red Vega, on the grass");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H34_Flicker2"));
			Point.AnchorId = FName(TEXT("H34"));
			Point.BeatId = FName(TEXT("H34B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A fuel tank, leaking");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H34_Flicker3"));
			Point.AnchorId = FName(TEXT("H34"));
			Point.BeatId = FName(TEXT("H34B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("A flight plan, marked Paris");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H35_Flicker1"));
			Point.AnchorId = FName(TEXT("H35"));
			Point.BeatId = FName(TEXT("H35B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("A ladder, down the leg of the Eagle");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H35_Flicker2"));
			Point.AnchorId = FName(TEXT("H35"));
			Point.BeatId = FName(TEXT("H35B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A flag, folded, in a pouch");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H35_Flicker3"));
			Point.AnchorId = FName(TEXT("H35"));
			Point.BeatId = FName(TEXT("H35B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("A sample bag, empty, waiting");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H36_Flicker1"));
			Point.AnchorId = FName(TEXT("H36"));
			Point.BeatId = FName(TEXT("H36B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("A coil, wound for a rotating field");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H36_Flicker2"));
			Point.AnchorId = FName(TEXT("H36"));
			Point.BeatId = FName(TEXT("H36B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A rotor, that turns with no brushes");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H36_Flicker3"));
			Point.AnchorId = FName(TEXT("H36"));
			Point.BeatId = FName(TEXT("H36B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("A patent, dated May 1");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H37_Flicker1"));
			Point.AnchorId = FName(TEXT("H37"));
			Point.BeatId = FName(TEXT("H37B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("A store, of a thousand numbers");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H37_Flicker2"));
			Point.AnchorId = FName(TEXT("H37"));
			Point.BeatId = FName(TEXT("H37B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A mill, that grinds the numbers");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H37_Flicker3"));
			Point.AnchorId = FName(TEXT("H37"));
			Point.BeatId = FName(TEXT("H37B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("A chain of cards, punched for the loom");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H38_Flicker1"));
			Point.AnchorId = FName(TEXT("H38"));
			Point.BeatId = FName(TEXT("H38B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("A tape, of call numbers");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H38_Flicker2"));
			Point.AnchorId = FName(TEXT("H38"));
			Point.BeatId = FName(TEXT("H38B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A subroutine, on the library tape");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H38_Flicker3"));
			Point.AnchorId = FName(TEXT("H38"));
			Point.BeatId = FName(TEXT("H38B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("A notebook, of copied code");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H39_Flicker1"));
			Point.AnchorId = FName(TEXT("H39"));
			Point.BeatId = FName(TEXT("H39B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("A cell, of six dots");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H39_Flicker2"));
			Point.AnchorId = FName(TEXT("H39"));
			Point.BeatId = FName(TEXT("H39B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("An awl, blunted for punching");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H39_Flicker3"));
			Point.AnchorId = FName(TEXT("H39"));
			Point.BeatId = FName(TEXT("H39B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("A book, of words by means of dots");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H4_Flicker1"));
			Point.AnchorId = FName(TEXT("H4"));
			Point.BeatId = FName(TEXT("H4B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("A limestone block, cut");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H4_Flicker2"));
			Point.AnchorId = FName(TEXT("H4"));
			Point.BeatId = FName(TEXT("H4B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A reed plan, drawn");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H4_Flicker3"));
			Point.AnchorId = FName(TEXT("H4"));
			Point.BeatId = FName(TEXT("H4B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("A copper chisel, worn");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H40_Flicker1"));
			Point.AnchorId = FName(TEXT("H40"));
			Point.BeatId = FName(TEXT("H40B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("A checklist, for the launch");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H40_Flicker2"));
			Point.AnchorId = FName(TEXT("H40"));
			Point.BeatId = FName(TEXT("H40B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A satellite, for Canada");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H40_Flicker3"));
			Point.AnchorId = FName(TEXT("H40"));
			Point.BeatId = FName(TEXT("H40B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("An arm, that reaches for the stars");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H5_Flicker1"));
			Point.AnchorId = FName(TEXT("H5"));
			Point.BeatId = FName(TEXT("H5B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("A circle, in the sand");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H5_Flicker2"));
			Point.AnchorId = FName(TEXT("H5"));
			Point.BeatId = FName(TEXT("H5B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A lever, by the wall");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H5_Flicker3"));
			Point.AnchorId = FName(TEXT("H5"));
			Point.BeatId = FName(TEXT("H5B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("A mirror, catching the sun");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H6_Flicker1"));
			Point.AnchorId = FName(TEXT("H6"));
			Point.BeatId = FName(TEXT("H6B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("A scroll, on Euclid");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H6_Flicker2"));
			Point.AnchorId = FName(TEXT("H6"));
			Point.BeatId = FName(TEXT("H6B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A star chart, on Ptolemy");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H6_Flicker3"));
			Point.AnchorId = FName(TEXT("H6"));
			Point.BeatId = FName(TEXT("H6B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("A sum, on Diophantus");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H7_Flicker1"));
			Point.AnchorId = FName(TEXT("H7"));
			Point.BeatId = FName(TEXT("H7B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("A sketch, of a wing");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H7_Flicker2"));
			Point.AnchorId = FName(TEXT("H7"));
			Point.BeatId = FName(TEXT("H7B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A study, of a hand");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H7_Flicker3"));
			Point.AnchorId = FName(TEXT("H7"));
			Point.BeatId = FName(TEXT("H7B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("A smile, half-painted");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H8_Flicker1"));
			Point.AnchorId = FName(TEXT("H8"));
			Point.BeatId = FName(TEXT("H8B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("A gear, drawn in ink");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H8_Flicker2"));
			Point.AnchorId = FName(TEXT("H8"));
			Point.BeatId = FName(TEXT("H8B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A punched card, blank");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H8_Flicker3"));
			Point.AnchorId = FName(TEXT("H8"));
			Point.BeatId = FName(TEXT("H8B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("A number, in the margin");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H9_Flicker1"));
			Point.AnchorId = FName(TEXT("H9"));
			Point.BeatId = FName(TEXT("H9B.3"));
			Point.Location = FVector(1000, 300, 120.0);
			Point.Label = TEXT("A crucible, cooling");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H9_Flicker2"));
			Point.AnchorId = FName(TEXT("H9"));
			Point.BeatId = FName(TEXT("H9B.3"));
			Point.Location = FVector(600, -300, 120.0);
			Point.Label = TEXT("A sample, glowing faintly");
			Points.Add(Point);
		}
		{
			FEchoFlickerPoint Point;
			Point.TriggerId = FName(TEXT("TRG_H9_Flicker3"));
			Point.AnchorId = FName(TEXT("H9"));
			Point.BeatId = FName(TEXT("H9B.3"));
			Point.Location = FVector(1200, 0, 120.0);
			Point.Label = TEXT("A notebook, open");
			Points.Add(Point);
		}
		return Points;
	}();
	return Flickers;
}

TArray<FEchoFlickerPoint> FEchoFlickerData::FindFlickersForAnchor(FName AnchorId)
{
	TArray<FEchoFlickerPoint> Found;
	for (const FEchoFlickerPoint& Point : GetAllFlickers())
	{
		if (Point.AnchorId == AnchorId)
		{
			Found.Add(Point);
		}
	}
	return Found;
}

const FEchoFlickerPoint* FEchoFlickerData::FindFlicker(FName TriggerId)
{
	for (const FEchoFlickerPoint& Point : GetAllFlickers())
	{
		if (Point.TriggerId == TriggerId)
		{
			return &Point;
		}
	}
	return nullptr;
}
