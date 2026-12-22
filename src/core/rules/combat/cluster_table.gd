class_name ClusterTable
extends RefCounted
## Missiles that hit, by rack size and 2d6 roll (index 0 = roll of 2).
## Every column of the book's table (p. 74), checked against it, plus the
## 8, 16, 18, 24 and 25 columns battle armor squads need (MegaMek's table).

const TABLE := {
	2: [1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2],
	3: [1, 1, 1, 2, 2, 2, 2, 2, 3, 3, 3],
	4: [1, 2, 2, 2, 2, 3, 3, 3, 3, 4, 4],
	5: [1, 2, 2, 3, 3, 3, 3, 4, 4, 5, 5],
	6: [2, 2, 3, 3, 4, 4, 4, 5, 5, 6, 6],
	7: [2, 2, 3, 4, 4, 4, 4, 6, 6, 7, 7],
	8: [2, 3, 3, 4, 4, 5, 5, 6, 7, 8, 8],
	9: [3, 3, 4, 5, 5, 5, 5, 7, 7, 9, 9],
	10: [3, 3, 4, 6, 6, 6, 6, 8, 8, 10, 10],
	12: [4, 4, 5, 8, 8, 8, 8, 10, 10, 12, 12],
	15: [5, 5, 6, 9, 9, 9, 9, 12, 12, 15, 15],
	16: [5, 5, 7, 10, 10, 10, 10, 13, 13, 16, 16],
	18: [6, 6, 8, 11, 11, 11, 11, 14, 14, 18, 18],
	20: [6, 6, 9, 12, 12, 12, 12, 16, 16, 20, 20],
	24: [8, 8, 10, 16, 16, 16, 16, 20, 20, 24, 24],
	25: [8, 8, 10, 16, 16, 16, 16, 21, 21, 25, 25],
	30: [10, 10, 12, 18, 18, 18, 18, 24, 24, 30, 30],
	40: [12, 12, 18, 24, 24, 24, 24, 32, 32, 40, 40],
}


static func hits(rack: int, roll: int) -> int:
	var row: Array = TABLE.get(rack, [])
	if row.is_empty():
		return rack
	return row[clampi(roll, 2, 12) - 2]


## Average missiles hitting, for advice; `bonus` is added to the roll (Artemis).
static func expected(rack: int, bonus: int = 0) -> float:
	var total := 0.0
	for a in range(1, 7):
		for b in range(1, 7):
			total += hits(rack, a + b + bonus)
	return total / 36.0
