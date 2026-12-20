#include <iostream>    // cout
#include <string>      // string
#include <vector>      // vector
#include <optional>    // optional, nullopt
#include <ctime>       // time_t
#include <map>
using namespace std;

// spot, level, price, vehicle, parkinglot

enum class Size { Small, Medium, Large};

class Spot {
private:
	Size size;
	int id;
	bool occupied = false;

public:
	Spot(int id, Size size)	: id(id), size(size) {}
	bool canFit(Size vehicleSize) const {
		return !occupied && vehicleSize <= size;
	}
	void park() { occupied = true; }
	void free() {occupied = false; }
};

enum class VehicleType { Bike, Car, Truck };

class Vehicle {
private:
	string plate;
	Size size;
	VehicleType type;

public:
	Vehicle(string plate, Size size, VehicleType type) : plate(plate), size(size), type(type) {}

	virtual ~Vehicle() = default;

	Size getSize() const { return size; }
    VehicleType getType() const { return type; }
};

class Car : public Vehicle {
public:
	Car(string plate) : Vehicle(plate,Size::Medium,VehicleType::Car) {}
};

class Level {
private:
	int floor;
	vector<Spot> spots;
public:
	Level(int floor, vector<Spot> spots) : floor(floor), spots(spots) {}
    Spot* findFreeSpot(Size size) {
		for(Spot& s: spots) {
			if(s.canFit(size)) return &s;
		}
		return nullptr;
	}
};

class Ticket {
private:
	Vehicle* vehicle;
	Spot* spot;
	time_t entryTime;
public:
	Ticket(Vehicle* vehicle, Spot* spot, time_t entryTime) : vehicle(vehicle), spot(spot), entryTime(entryTime) {}

	Vehicle* getVehicle() const {
		return vehicle;
	}

	Spot* getSpot() const {
		return spot;
	}

	time_t getEntryTime() const {
		return entryTime;
	}
};

class Price {
private:
	map<VehicleType, double> rates;

public:
	Price(map<VehicleType, double> rates) : rates(rates) {}

	double calculateFee(const Ticket& ticket, time_t now) const {
		time_t hours = now - ticket.getEntryTime();
		VehicleType type = ticket.getVehicle()->getType();

		return hours*rates.at(type);
    }
};

class ParkingLot {
private:
	vector<Level> levels;
	Price price;
public:
	ParkingLot(vector<Level> levels, Price price) : levels(levels), price(price) {}

	optional<Ticket> enter(Vehicle* v, int now) {
        for (Level& level : levels) {
            Spot* spot = level.findFreeSpot(v->getSize());
            if (spot != nullptr) {
                spot->park();                    
                return Ticket(v, spot, now);     
            }
        }
        return nullopt;                          
    }

	double exit(const Ticket& ticket, time_t now) {
		double fee = price.calculateFee(ticket, now);
		ticket.getSpot()->free();

		return fee;
	}
};

int main() {
    vector<Level> levels = { Level(1, { Spot(1, Size::Small), Spot(2, Size::Medium) }) };
    map<VehicleType, double> rates = {
        {VehicleType::Bike, 20}, {VehicleType::Car, 50}, {VehicleType::Truck, 100}
    };
    Price price(rates);
    ParkingLot lot(levels, price);

    Car a("KA01"), b("KA02");
    optional<Ticket> t = lot.enter(&a, 0);
    cout << t.has_value() << "\n";                    // 1: parked
    cout << lot.enter(&b, 0).has_value() << "\n";     // 0: full
    cout << lot.exit(*t, 3) << "\n";                  // 150: 3 hours x 50
    cout << lot.enter(&b, 3).has_value() << "\n";     // 1: the spot is free again
}