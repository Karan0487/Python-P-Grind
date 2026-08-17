import java.util.Scanner;
public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter the number of elements in the array: ");
        int n = sc.nextInt(); 
        int[] arr = new int[n];
        System.out.println("Enter " + n + " elements:");
        for (int i = 0; i < n; i++) {
            arr[i] = sc.nextInt();
        }
        int largest = arr[0];
        int smallest = arr[0];
        for (int i = 1; i < n; i++) {
            if (arr[i] > largest) {
                largest = arr[i];
            }
            if (arr[i] < smallest) {
                smallest = arr[i];
            }
        }
 
        System.out.println("Largest element: " + largest);
        System.out.println("Smallest element: " + smallest);
 
        sc.close();
        int[][][] arr3 = {
          {
          {1,2,3},
          {4,5,6},
          {7,8,9},
          {10,11,12},
          },
          {
          {13,14,15},
          {16,17,18},
          {19,20,21},
          {22,23,24},
          }

        };
        for (int a=0;a<2;a++){
            for (int b=0;b<4;b++){
                for (int c=0;c<3;c++){
                    System.out.println(++arr3[a][b][c]);
                }
            }
        }
    }
}