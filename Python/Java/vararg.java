public class vararg {
    static void display(int... nums){
        for(int n : nums){
            System.out.println(n);
        }
    }
    public static void main (String[] args){
        display(1,2,3,4,5);
        display(1,2);
    }
}
