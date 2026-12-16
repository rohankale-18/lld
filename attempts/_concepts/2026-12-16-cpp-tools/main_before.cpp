// YOUR VERSION before the coach's edits (kept for reference). Compare with main.cpp.
// What changed in main.cpp:
//   1. park() returns optional<int> (the spot id, or nullopt if full) instead of void
//        -> the caller learns WHICH spot it got (needed to print a ticket).
//   2. leave() returns bool, and returns as soon as it releases the spot
//        -> the caller learns whether a car actually left.
//   3. No cout inside Spot / Garage. Printing moved to tryPark / tryLeave next to main
//        -> domain classes return results; the caller decides how to show them (SRP).
//   4. Removed unused #include <memory>.
#include <iostream>
#include <memory>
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
		cout<< "Occupied spot with id: " << id_ <<endl;
	}

	void release() {
		occupied_ = false;
		cout<< "Released spot with id: " << id_ <<endl;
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

	void park(SpotType type) {
		for(auto& s: spots_) {
			if(s.type() == type && !s.occupied()) {
				s.occupy();
				return;
			}
		}
		cout<<"Lot full"<<endl;
	}

	void leave(int id) {
		for(auto& s: spots_) {
			if(s.id() == id && s.occupied()) {
				s.release();
			}
		}
	}
};



int main() {
	Garage g;
	g.addSpot(Spot(1,SpotType::Small));
	g.addSpot(Spot(2,SpotType::Large));

	g.park(SpotType::Large);
	g.park(SpotType::Large);
	g.leave(2);
	g.park(SpotType::Large);
}
