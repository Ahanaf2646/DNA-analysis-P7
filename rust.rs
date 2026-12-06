use std::io;
use rand::Rng;

fn main() {
    println!("=== Number Guessing Game ===");
    println!("I'm thinking of a number. Can you guess it?\n");

    loop {
        // Choose difficulty
        println!("Select difficulty:");
        println!("1. Easy   (1-20,  8 attempts)");
        println!("2. Medium (1-50,  6 attempts)");
        println!("3. Hard   (1-100, 5 attempts)");
        print!("Enter choice (1-3): ");

        let mut choice = String::new();
        io::stdin().read_line(&mut choice).expect("Failed to read input");

        let (max_number, max_attempts) = match choice.trim() {
            "1" => (20, 8),
            "2" => (50, 6),
            "3" => (100, 5),
            _ => {
                println!("Invalid choice. Defaulting to Medium.\n");
                (50, 6)
            }
        };

        let secret = rand::thread_rng().gen_range(1..=max_number);
        let mut attempts_left = max_attempts;
        let mut won = false;

        println!("\nI've picked a number between 1 and {}.", max_number);
        println!("You have {} attempts. Good luck!\n", max_attempts);

        while attempts_left > 0 {
            print!("Enter your guess ({} left): ", attempts_left);

            let mut guess = String::new();
            io::stdin().read_line(&mut guess).expect("Failed to read input");

            let guess: u32 = match guess.trim().parse() {
                Ok(num) => num,
                Err(_) => {
                    println!("Please enter a valid number!\n");
                    continue;
                }
            };

            if guess < 1 || guess > max_number {
                println!("Number must be between 1 and {}.\n", max_number);
                continue;
            }

            attempts_left -= 1;

            if guess == secret {
                println!("\n Correct! You guessed it in {} attempt(s)!", 
                         max_attempts - attempts_left);
                won = true;
                break;
            } else if guess < secret {
                println!("Too low!");
            } else {
                println!("Too high!");
            }

            if attempts_left > 0 {
                println!();
            }
        }

        if !won {
            println!("\n Out of attempts! The number was {}.", secret);
        }

        // Play again?
        print!("\nPlay again? (y/n): ");
        let mut again = String::new();
        io::stdin().read_line(&mut again).expect("Failed to read input");

        if again.trim().to_lowercase() != "y" {
            println!("\nThanks for playing! Goodbye.");
            break;
        }

        println!("\n----------------------------\n");
    }
}
