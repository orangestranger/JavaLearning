package GuessNumberGame;
public class GuessGame {
    Players p1;
    Players p2;
    Players p3;

    public void startGame() {
        p1 = new Players();
        p2 = new Players();
        p3 = new Players();

        int targetNumber = (int) (Math.random() * 10);
        System.out.println("I'm thinking of a number between 0 and 9...");

        boolean hasWinner = false;

        while (!hasWinner) {
            System.out.println("Number to guess is " + targetNumber);

            p1.guess();
            p2.guess();
            p3.guess();

            if (p1.number == targetNumber) {
                System.out.println("Player 1 got it right!");
                hasWinner = true;
            }
            if (p2.number == targetNumber) {
                System.out.println("Player 2 got it right!");
                hasWinner = true;
            }
            if (p3.number == targetNumber) {
                System.out.println("Player 3 got it right!");
                hasWinner = true;
            }

            if (!hasWinner) {
                System.out.println("Players will have to try again!");
            }
        }
    }
}