#include <iostream>
#include <string>
#include <vector>
#include <optional>
using namespace std;

enum class SpotType { Small, Large };

class Spot {
	int id_;
	SpotType type_;
	bool occupied_ = false;
public:
	explicit Spot(int id,SpotType type) : id_(id), type_(type) {}
	int id() const { return id_; }
	SpotType type() const {
		return type_;
	}
	bool occupied() const {
		return occupied_;
	}
	void occupy() {
		occupied_ = true;
	}

	void release() {
		occupied_ = false;
	}
};

class Garage {
	vector<Spot> spots_;
public:
	void addSpot(const Spot& s) {
		spots_.push_back(s);
	}

	optional<int> findFreeSpot(SpotType type) const {
		for(const auto& s: spots_) {
			if(s.type() == type && !s.occupied()) {
				return s.id();
			}
		}

		return nullopt;
	}

	// returns the spot id, or nullopt if no free spot of this type
	optional<int> park(SpotType type) {
		for(auto& s: spots_) {
			if(s.type() == type && !s.occupied()) {
				s.occupy();
				return s.id();
			}
		}
		return nullopt;
	}

	// returns true if a car actually left that spot
	bool leave(int id) {
		for(auto& s: spots_) {
			if(s.id() == id && s.occupied()) {
				s.release();
				return true;
			}
		}
		return false;
	}
};

// the caller decides how to show results; Garage only returns them
void tryPark(Garage& g, SpotType type) {
	auto spot = g.park(type);
	if (spot) cout << "Parked at spot " << *spot << "\n";
	else      cout << "Lot full\n";
}

void tryLeave(Garage& g, int id) {
	if (g.leave(id)) cout << "Car left spot " << id << "\n";
	else             cout << "Spot " << id << " was not occupied\n";
}

int main() {
	Garage g;
	g.addSpot(Spot(1,SpotType::Small));
	g.addSpot(Spot(2,SpotType::Large));

	tryPark(g, SpotType::Large);   // spot 2
	tryPark(g, SpotType::Large);   // full
	tryLeave(g, 2);                // leaves
	tryLeave(g, 2);                // already empty -> false
	tryPark(g, SpotType::Large);   // spot 2 again
}