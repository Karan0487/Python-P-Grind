#include <iostream>
#include <bits/stdc++.h>
using namespace std;
int y = 0;
int arraysum(int arr[],int size){
    if (size==0)
        return 0;
    return arr[size-1]+arraysum(arr,size-1);
}
int printtoten(int y){
    if (y == 10){
      return 0;  
    }
    cout << "\n" << y ;
    y++;
    printtoten(y);
}

vector<int> reversearray(vector<int> z){
    int n = z.size();
    vector<int> arr(n);
    for (int i=0;i < n;i++){
        arr[i]=z[n-1-i];
    }
    return arr;
}
int main(){
int x[] = {2,3,4,5,7};
int size = sizeof(x)/sizeof(x[0]);
int sum = arraysum(x,size);
cout << sum;
printtoten(y);
return 0;
}