public class bas {
    // The "main" method is where the program starts
    public static void main(String[] args) {
        
        // 1. Data Types & Variables
        int age = 21;
        double price = 19.99;
        String name = "Christian";
        boolean isStudent = true;

        // 2. Control Structures (If/Else)
        if (age >= 18) {
            System.out.println(name + " is an adult.");
        }

        // 3. Loops (Control Structures)
        for (int i = 1; i <= 3; i++) {
            System.out.println("Loop iteration: " + i);
        }

        // 4. Using OOP (Creating an Object)
        Developer myDev = new Developer("Christian", "Java");
        myDev.introduce();
    }
}

// 5. OOP: A Simple Class
class Developer {
    String name;
    String language;

    // Constructor
    Developer(String n, String l) {
        this.name = n;
        this.language = l;
    }

    void introduce() {
        System.out.println("Hi, I am " + name + " and I code in " + language);
    }
}
