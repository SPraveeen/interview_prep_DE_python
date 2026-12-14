def factors(n):
  factorlist=[]
  for i in range(1,n+1):
    if n%i==0:
      factorlist.append(i)
  return factorlist

def prime(n):
  return (factors(n)==[1,n])  

def prime(n):
  return(len(factors(n))==2)

# list all prime nos
primelist=[]
for i in range(1,101):
  if prime(i):
    primelist.append(i)
print(primelist)

def countPrimes(m):
  (count,i,pl)=(0,1,[])
  while count<m:
    if prime(i):
      (count,pl)=(count+1,pl+[i])
    i+=1
  return(pl)

##other way of checking -> find the numbers in the middle's
def find_prime(m):
  result=True
  for i in range(2,n):
    if(n%i)==0:
      result=False
  return(result)

## terminate once we got one as itself it will be not prime, no use of checking other
def find_prime(m):
  result=True
  for i in range(2,n):
    if(n%i)==0:
      result=False
      break
  return(result)

## instead of using fbreak
def find_prime(n):
  (result,i)=(True,2)
  while(result and (i<n)):
    if (n%i)==0:
      result=False
    i+=1
  return(result)

## to reduce the n use sqrt of n
import math
def find_prime(n):
  (result,i)=(True,2)
  while(result and (i< math.sqrt(n))):
    if (n%i)==0:
      result=False
    i+=1
  return(result)

## find prime differences
def primediff(n):
  lastprime=2
  pd={}
  for i in range(3,n+1):
    if prime(i):
      d=i-lastprime
      lastprime=i
      if d in pd.keys():
        pd[d]+=1
      else:
        pd[d]=1
  return pd
