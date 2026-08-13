#include <iostream>
#include <vector>
#include <algorithm>
#include <bits/stdc++.h>
using namespace std;
int main(){
    for (int i=0;i<7;i++){
        for (int j=0;j<7;j++){
            int top = i;
            int left = j;
            int bottom = 6-i;
            int right = 6-j;
            cout << (4-min(min(top,bottom),min(left,right)));
        }       
        cout << "\n";
    }
}
// new type of array that can be edited , vector

