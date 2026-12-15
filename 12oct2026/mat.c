#include<stdio.h>
int main()
{
    int i,j,r,c,sumr=0,sumc=0;
    scanf("%d %d",&r,&c);
    int a[r][c];
    for(i=0;i<r;i++)
    {
        for (j=0;j<c;j++)
        {
        scanf("%d",&a[i][j]);   
         }
}
for(i=0;i<r;i++)
    {
        for (j=0;j<c;j++)
        {
        sumr+=a[i][j];
         }
}

for(j=0;j<r;j++)
    {
        for (i=0;i<c;i++)
        {
        sumc+=a[i][j];
         }
}
printf("%d %d",sumr,sumc);
}
