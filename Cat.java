class Cat {
    int size;
    String breed;
    String name;

    void meow() {
        System.out.println("Meow");
    }
}

class CatTestDrive {
    public static void main(String[] args) {
        Cat c = new Cat();
        c.size = 10;
        c.name = "mimi";
        c.meow();
        System.out.println("name：" + c.name + "\n" + "size: " + c.size);
    }
}
