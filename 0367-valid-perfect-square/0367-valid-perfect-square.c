#include <math.h>
bool isPerfectSquare(int num) {
    if(num<2){
        return true;
    }
    long left = 1;
    long right = num / 2;
    int ans = 0;

    while (left <= right) {
        long int mid = left + (right - left) / 2;
        long int square = mid * mid;

        if (square == num) {
            return true;
        } else if (square < num) {
            ans = mid;       // Save the closest smaller root
            left = mid + 1;  // Search the right half
        } else {
            right = mid - 1; // Search the left half
        }
    }

    return false;
   
}