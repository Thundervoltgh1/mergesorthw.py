#Divide and Conquer algorithm
#time complexity O(n log n)
def merge_sort(arr,low,high):
    if low < high:
        mid=(low+high)//2
        merge_sort(arr,low,mid)
        #left half
        merge_sort(arr,mid+1,high)
        merge(arr,low,mid,high)

def merge(arr,low,mid,high):
    a=[]#temporary array to hold sorted values
    start1= low #start index of left half
    start2= mid+1 # index of right half
    while start1 <= mid and start2 <= high:
        if arr[start1]> arr [start2]:
            a.append(arr[start1])
            start1+=1
        else:
            a.append(arr[start2])
            start2+=1
    while start1<= mid: #when the left is sorted
        a.append(arr[start1])
        start1+=1
    while start2<= high: #when the right is sorted
        a.append(arr[start2])
        start2+=1
    j=0
    for i in range(low,high+1):
        arr[i]=a[j]
        j+=1
arr=[1,9,4,2,7,3,0,5]
length=len(arr)
merge_sort(arr,0,length-1)
print(arr)