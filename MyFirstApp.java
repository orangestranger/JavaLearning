public class MyFirstApp {
    public static void main(String[] args) {
        int x = 5;
        while (x < 10) {
            System.out.println("this is x: " + x);
            x++;
        }
        System.out.println("I Rule!");
        System.out.println("The World");
        bark();
    }
    static void bark() {
        System.out.println("Woof");
    }
}