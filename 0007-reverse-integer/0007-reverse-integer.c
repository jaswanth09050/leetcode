#include <limits.h> // Use Integer.MAX_VALUE / Integer.MIN_VALUE in Java

int reverse(int x) {
    long result = 0;
    while (x != 0) {
        int last_digit = x % 10;
        x = x / 10;
        result = result * 10 + last_digit;
    }
    
    // Check for 32-bit signed integer overflow
    if (result > INT_MAX || result < INT_MIN) {
        return 0;
    }
    
    return (int)result;
}
