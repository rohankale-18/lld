#include <iostream>
#include <memory>
#include <string>
#include <vector>
using namespace std;

// TODO 1: Shape interface (area, name, virtual destructor)
class Shape {
public: 
    virtual double area() const = 0;
    virtual string name() const = 0;
    virtual ~Shape() = default;
};

// TODO 2: Circle and Rectangle
class Circle : public Shape {
    double r_;

public:
    explicit Circle(double r) : r_(r) {};
    double area() const override { return 3.141*r_*r_; }
    string name() const override { return "Circle"; }
};
class Rectangle : public Shape {
    double l_,b_;

public:
    explicit Rectangle(double l, double b) : l_(l), b_(b) {};
    double area() const override { return l_*b_; }
    string name() const override { return "Rectangle"; }
};

int main() {
    // TODO 3: vector<unique_ptr<Shape>>, print each name + area, then total area
    vector<unique_ptr<Shape>> shapes;
    shapes.push_back(make_unique<Circle>(3.0));
    shapes.push_back(make_unique<Rectangle>(3.0,4.0));
    double total=0;

    for(const auto& s:shapes) {
        cout<<s->area()<<" "<<s->name()<<endl;
        total+=s->area();
    }

    cout<<"Total area: " << total <<endl;
}
