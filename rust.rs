fn main() {
    let mut a = 0;
    let mut b = 1;

    println!("First 10 Fibonacci numbers:");

    for i in 1..=10 {
        print!("{} ", a);
        let next = a + b;
        a = b;
        b = next;
    }

    println!(); // newline at the end
}
