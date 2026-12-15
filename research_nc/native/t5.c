/* SPDX-License-Identifier: LicenseRef-JEPA-NC-1.0 */
#include <stdint.h>
#include <stddef.h>
/* Canonical T5 exact dot; output unchanged on error. */
int jepa_t5_dot(const int8_t *x,const uint8_t *b,size_t len,size_t n,int32_t *out){
    static const unsigned pow3[5]={81,27,9,3,1};
    if(!x||!b||!out||n>16777215u||len!=(n+4u)/5u)return -1;
    for(size_t j=0;j<len;j++)if(b[j]>242u)return -1;
    if(n%5u&&b[len-1]%pow3[n%5u-1]!=0u)return -1;
    int32_t sum=0;
    for(size_t i=0;i<n;i++){int t=(int)((b[i/5u]/pow3[i%5u])%3u)-1;sum+=(int32_t)x[i]*t;}
    *out=sum;return 0;
}
int jepa_t5_selftest(void){
    int8_t x[5]={127,-128,3,-4,5};uint8_t b[1]={196};int32_t y=99;
    if(jepa_t5_dot(x,b,1,5,&y)||y!=120)return 1;
    b[0]=243;y=99;if(jepa_t5_dot(x,b,1,5,&y)==0||y!=99)return 2;
    b[0]=1;if(jepa_t5_dot(x,b,1,1,&y)==0)return 3;
    return 0;
}
#ifdef JEPA_TEST_MAIN
#include <stdio.h>
int main(void){int r=jepa_t5_selftest();printf("CDC-T5 native selftest: %d\n",r);return r;}
#endif
