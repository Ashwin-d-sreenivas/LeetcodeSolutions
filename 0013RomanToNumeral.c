int romanToInt(char* s) {
    int len;
    len=strlen(s);
    int sum=0;

    for(int i=0;i<len;i++){
        int let;
        if(s[i]=='I'){
            let=1;
        }
        else if(s[i]=='V'){
            let=5;
        }
        else if(s[i]=='X'){
            let=10;
        }
        else if(s[i]=='L'){
            let=50;
        }
        else if(s[i]=='C'){
            let=100;
        }
        else if(s[i]=='D'){
            let=500;
        }
        else if(s[i]=='M'){
            let=1000;
        }
        int next=0;
        if(i+1<len){
            if(s[i+1]=='I'){
                next=1;
            }
            else if(s[i+1]=='V'){
                next=5;
            }
            else if(s[i+1]=='X'){
                next=10;
            }
            else if(s[i+1]=='L'){
                next=50;
            }
            else if(s[i+1]=='C'){
                next=100;
            }
            else if(s[i+1]=='D'){
                next=500;
            }
            else if(s[i+1]=='M'){
                next=1000;
            }
        }
        if(let>=next){
            sum+=let;
        }
        else{
            sum+=next-let;
            i++;
        }
        
    }
    return sum;
}
