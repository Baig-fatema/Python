class Demo{
    static int count=0;
    public static void main(String[] args) {
        Demo.count++;
        System.out.println(count);
        Demo d=new Demo();
        d.Print_Static();
        count=90;
        System.out.println(Demo.count);
    }
    public void Print_Static(){
        System.out.println(count);
    }
}