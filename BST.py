class treeNode:
  def __init__(self,data):
    self.left=None
    self.data=data
    self.right=None
def insert_to_BST(root,key):
  if root is None:
    return treeNode(key)
  if key < root.data:
    root.left=insert_to_BST(root.left,key)
  elif key >root.data:
    root.right=insert_to_BST(root.right,key)
  return root
def BinarySearch(root,key):
  if root is None:
    return False
  if root.data==key:
    return True
  if key <root.data:
    return BinarySearch(root.left,key)
  elif key>root.data:
    return BinarySearch(root.right,key)

def FindMin(root):
  if root is None:
    return False
  if  root.left== None:
    return root.data
  else: return FindMin(root.left)
def FindMax(root):
  if root is None:
    return False
  if  root.right== None:
     return root.data
  else: return FindMax(root.right)
def inorder(root):
  if root!= None:
    inorder(root.left)
    print(root.data,end="--")
    inorder(root.right)
root= None
keys=[7,8,9,10,11,4,3,2,1]
print("\n keys :",keys)
for key in keys:
  root =insert_to_BST(root,key)
key=int(input("\n enter key to search :"))
if BinarySearch(root,key):
  print("key found")
else:
  print("key not found")
print("Inorder traversal:")
inorder(root)
print("\nMinimum :",FindMin(root))
print("Maximum :",FindMax(root))

