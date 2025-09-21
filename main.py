import numpy as np



def genMatrixOne(size,min,max):
  while True:
    a = np.random.randint(min, max, (size, size))
    if np.linalg.det(a) == 1:
      break
  return a

def splitStr(st, length, alph):
  st1 = st
  if len(st1) % length != 0:
    st1 = st1 + alph[-1] * (length - (len(st1) % length))
  pieces = []
  for i in range(0, len(st), length):
    pieces.append(st1[i:i+length])
  return pieces

def vectorize(pieces,alph):
  vectors = []
  for piece in pieces:
    vector = []
    for ch in piece:
      vector.append(alph.find(ch))
    vectors.append(vector)
  return vectors

def encode(pieces,matrix,vector,n):
  vectors = []

  for piece in pieces:
    vect = np.dot(piece, matrix) + vector
    vectors.append(vect % n)

  return vectors

def print_vector(vectors,alphabet ):
  st = ""
  for vector in vectors:
    for char in vector:
      st = st + alphabet[int(char)]
  return st

def decode(pieces, inv_matrix, vector, n):
  vectors = []

  for piece in pieces:
    left = (np.array(piece) - vector) % n
    vect = np.dot(left, inv_matrix)
    vectors.append(vect % n)

  return vectors


alphabet = "АОИУНТК_"

string = "У_АНТОНА_ОКУНИ"



m = 3

al = "АОУЫНТ_"

s = "У_АННЫ_НОТЫ"

print(f"Исходная строка: {string}")
print(f"Алфавит: {alphabet}")

print(f"Разделение строки по {m} символов: ",splitStr(s, m, al))
n = len(alphabet)

pieces = vectorize(splitStr(string, m, alphabet), alphabet)

a = np.array([[1, 3, 4],
     [1, 2, 3],
     [0, 4, 3]])

h = [1, 2, 3]

a_inv = np.linalg.inv(a)
for i in range(m):
  for j in range(m):
    a_inv[i][j] = a_inv[i][j] % n


print("Вектора: ", pieces)

encoded = encode(pieces, a, h, n)
decoded = decode(encoded, a_inv, h, n)

print("Зашифрованная строка: ", print_vector(encoded, alphabet))

print("Расшифрованная строка: ", print_vector(decoded, alphabet))