class student{
    constructor(name,age){
        this.name = name;
        this.age = age;
    }
    display(){
        console.log(`Hello ${this.name} your age is ${this.age}`)
    }
}

const student1 = new student("Arjun",25);
student1.display();