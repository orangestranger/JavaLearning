public class Loopy{
    public static void main(String[] args) {
        int x = 1;
        System.out.println("我在循环外");
        System.out.println("这是x的值" + x);
        while (x < 7) {
            
            x = x + 1;
            System.out.println("我在循环内");
            System.out.println("这是x的值" + x);
        }
        System.out.println("我在循环外");
    }
}