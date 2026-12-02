void reverseString(char* s, int sSize) {
    int left=0;
    int right=sSize-1;
    for(int i=0; i<sSize/2;i++){
        char temp = s[left];
        s[left]=s[right];
        s[right]=temp;
        left++;
        right--;
    }
}