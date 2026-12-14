def find_gcp(m,n):
  ans=[]
  for i in range(1,min(m,n)+1):
    if m%i==0 and n%i==0:
      ans.append(i)
  return ans[-1]


# mrcf -> most recent common factor
def find_gcp(m,n):
  for i in range(1,min(m,n)+1):
    if m%i==0 and n%i==0:
      mrcf=i
  return mrcf
