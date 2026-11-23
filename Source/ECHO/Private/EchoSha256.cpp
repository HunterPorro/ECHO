// SHA-256 — implementation (FIPS 180-4).

#include "EchoSha256.h"
#include "Containers/StringConv.h"

namespace
{
	// The 64 round constants (first 32 bits of the fractional parts
	// of the cube roots of the first 64 primes).
	const uint32 Sha256K[64] =
	{
		0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
		0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
		0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
		0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
		0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85,
		0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
		0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3,
		0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2
	};

	// Initial hash values (first 32 bits of the fractional parts of
	// the square roots of the first 8 primes).
	const uint32 Sha256H0[8] =
	{
		0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a,
		0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19
	};

	uint32 RotRight(uint32 Value, uint32 Bits)
	{
		return (Value >> Bits) | (Value << (32 - Bits));
	}

	void HashBlock(const uint8* Block, uint32 State[8])
	{
		uint32 W[64];
		for (int32 i = 0; i < 16; ++i)
		{
			W[i] = (static_cast<uint32>(Block[i * 4]) << 24)
				| (static_cast<uint32>(Block[i * 4 + 1]) << 16)
				| (static_cast<uint32>(Block[i * 4 + 2]) << 8)
				| static_cast<uint32>(Block[i * 4 + 3]);
		}
		for (int32 i = 16; i < 64; ++i)
		{
			const uint32 S0 = RotRight(W[i - 15], 7) ^ RotRight(W[i - 15], 18) ^ (W[i - 15] >> 3);
			const uint32 S1 = RotRight(W[i - 2], 17) ^ RotRight(W[i - 2], 19) ^ (W[i - 2] >> 10);
			W[i] = W[i - 16] + S0 + W[i - 7] + S1;
		}

		uint32 A = State[0];
		uint32 B = State[1];
		uint32 C = State[2];
		uint32 D = State[3];
		uint32 E = State[4];
		uint32 F = State[5];
		uint32 G = State[6];
		uint32 H = State[7];

		for (int32 i = 0; i < 64; ++i)
		{
			const uint32 S1 = RotRight(E, 6) ^ RotRight(E, 11) ^ RotRight(E, 25);
			const uint32 Ch = (E & F) ^ ((~E) & G);
			const uint32 Temp1 = H + S1 + Ch + Sha256K[i] + W[i];
			const uint32 S0 = RotRight(A, 2) ^ RotRight(A, 13) ^ RotRight(A, 22);
			const uint32 Maj = (A & B) ^ (A & C) ^ (B & C);
			const uint32 Temp2 = S0 + Maj;

			H = G;
			G = F;
			F = E;
			E = D + Temp1;
			D = C;
			C = B;
			B = A;
			A = Temp1 + Temp2;
		}

		State[0] += A;
		State[1] += B;
		State[2] += C;
		State[3] += D;
		State[4] += E;
		State[5] += F;
		State[6] += G;
		State[7] += H;
	}
}

// -- FEchoSha256 -----------------------------------------------------------

FString FEchoSha256::HashString(const FString& Input)
{
	// The Python checksum is over canon.encode("utf-8") — the same
	// bytes, so the same hash. FTCHARToUTF8 gives the UTF-8 bytes
	// of the FString; Length() is the byte count without the
	// terminator.
	const FTCHARToUTF8 Utf8(*Input);
	return HashBytes(reinterpret_cast<const uint8*>(Utf8.Get()), Utf8.Length());
}

FString FEchoSha256::HashBytes(const uint8* Data, int32 Length)
{
	if (!Data || Length < 0)
	{
		return FString();
	}

	uint32 State[8];
	for (int32 i = 0; i < 8; ++i)
	{
		State[i] = Sha256H0[i];
	}

	// Padding (FIPS 180-4 §5.1.1): a 0x80 byte, zeros, then the
	// original length in bits as a 64-bit big-endian integer. The
	// padded message is a whole number of 64-byte blocks.
	const uint64 BitLength = static_cast<uint64>(Length) * 8;
	const int32 PaddedLength = ((Length + 9 + 63) / 64) * 64;
	TArray<uint8> Padded;
	Padded.SetNumZeroed(PaddedLength);
	if (Length > 0)
	{
		FMemory::Memcpy(Padded.GetData(), Data, Length);
	}
	Padded[Length] = 0x80;
	for (int32 i = 0; i < 8; ++i)
	{
		Padded[PaddedLength - 1 - i] = static_cast<uint8>((BitLength >> (8 * i)) & 0xFF);
	}

	for (int32 Offset = 0; Offset < PaddedLength; Offset += 64)
	{
		HashBlock(Padded.GetData() + Offset, State);
	}

	// Lowercase hex, big-endian per word — hashlib.hexdigest().
	FString Out;
	Out.Reserve(64);
	for (int32 i = 0; i < 8; ++i)
	{
		Out += FString::Printf(TEXT("%08x"), State[i]);
	}
	return Out;
}

FString FEchoSha256::ShortHash(const FString& FullHex)
{
	// game_state.py _save_checksum keeps the first 16 hex chars.
	return FullHex.Left(16);
}
