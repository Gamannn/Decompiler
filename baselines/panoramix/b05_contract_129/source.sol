# Palkeoramix decompiler. 

def storage:
  owner is address at storage 1
  balance is mapping of uint256 at storage 2
  rowQuiter is uint8 at storage 3

def st4ckCount(): # not payable
  return st4ckHeight.length

def owner(): # not payable
  return owner

def st4ckHeight(uint256 x): # not payable
  require x < st4ckHeight.length
  return uint256(st4ckHeight[x])

def wereld(uint256 _param1, uint256 _param2): # not payable
  require _param1 < st4ckHeight.length
  require _param2 < uint256(st4ckHeight[_param1])
  return address(stor[('array', ('param', '_param1'), ('name', 'st4ckHeight', 0)) + _param2])

def balance(address _param1): # not payable
  return balance[_param1]

def rowQuiter(): # not payable
  return bool(rowQuiter)

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def price(uint256 _count): # not payable
  return (5 * 10^15 * 2^_count)

def setRowQuiter(bool newValue): # not payable
  require caller == owner
  rowQuiter = uint8(newValue)

def withdraw(): # not payable
  call caller with:
     value balance[caller] wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  balance[caller] = 0

def buyBlock(uint256 x, uint256 y) payable: 
  balance[caller] += call.value
  require balance[caller] >= 5 * 10^15 * 2^y
  balance[caller] += -5 * 10^15 * 2^y
  if x != st4ckHeight.length:
      require x <= st4ckHeight.length
  else:
      require not rowQuiter
      st4ckHeight.length++
      if st4ckHeight.length > st4ckHeight.length + 1:
          mem[0] = 0
          idx = st4ckHeight.length + 1
          while sha3(0) + st4ckHeight.length > idx + sha3(mem[0]):
              stor[idx + sha3(mem[0])] = 0
              mem[0] = idx + sha3(mem[0])
              s = sha3(idx + sha3(mem[0]))
              while sha3(idx + sha3(mem[0])) + stor[idx + sha3(mem[0])] > s:
                  stor[s] = 0
                  s = s + 1
                  continue 
              idx = idx + 1
              continue 
  require x < st4ckHeight.length
  require y == uint256(st4ckHeight[x])
  require x < st4ckHeight.length
  uint256(st4ckHeight[x])++
  address(stor[('array', ('param', 'x'), ('name', 'st4ckHeight', 0)) + uint256(st4ckHeight[x])]) = caller
  if not y:
      balance[stor1] += 5 * 10^15 * 2^y
  else:
      require x < st4ckHeight.length
      require y - 1 < uint256(st4ckHeight[x])
      balance[address(stor[y + ('array', ('param', 'x'), ('name', 'stor0', 0))])] += 1375 * 10^11 * 3600 * 2^y / 100
      balance[stor1] += 5 * 10^15 * 2^y / 100


