// Bug hunt (written by coach): one line differs from a correct design. Find it.
#include <iostream>
#include <memory>
#include <string>
#include <vector>
using namespace std;

class Shape {
public:
    virtual double area() const = 0;
    virtual string name() const = 0;
    ~Shape() { cout << "  ~Shape cleanup\n"; }
};

class Circle : public Shape {
    double r_;
public:
    explicit Circle(double r) : r_(r) {}
    ~Circle() { cout << "  ~Circle cleanup (imagine: closing a file / releasing a parking spot)\n"; }
    double area() const override { return 3.14159 * r_ * r_; }
    string name() const override { return "Circle"; }
};

int main() {
    {
        vector<unique_ptr<Shape>> shapes;
        shapes.push_back(make_unique<Circle>(1.0));
        shapes.push_back(make_unique<Circle>(2.0));
        for (const auto& s : shapes) cout << s->name() << ": " << s->area() << "\n";
        cout << "-- vector going out of scope --\n";
    }
    cout << "-- done --\n";
}
