int mySqrt(int x) {
    if (x < 2) {
        return x;
    }

    long left = 1;
    long right = x / 2;
    int ans = 0;

    while (left <= right) {
        long mid = left + (right - left) / 2;
        long square = mid * mid;

        if (square == x) {
            return mid;
        } else if (square < x) {
            ans = mid;       // Save the closest smaller root
            left = mid + 1;  // Search the right half
        } else {
            right = mid - 1; // Search the left half
        }
    }

    return ans;
}
