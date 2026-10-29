# Palkeoramix decompiler. 

const name = Array(len=35, data=0xfe536d617274204164766572746973696e67205472616e73616374696f6e20546f6b65, mem[163 len 29], mem[221 len 3])
const totalSupply = 20000000000 * 10^18
const decimals = 18
const symbol = ''

def storage:
  owner is address at storage 0
  balanceOf is mapping of uint256 at storage 1
  allowance is mapping of uint256 at storage 2

def balanceOf(address account): # not payable
  require calldata.size - 4 >= 32
  return balanceOf[account]

def owner(): # not payable
  return owner

def allowance(address owner, address spender): # not payable
  require calldata.size - 4 >= 64
  return allowance[owner][spender]

#
#  Regular functions
#

def _fallback(?) payable: # default function
  stop

def transferOwnership(address newOwner): # not payable
  require calldata.size - 4 >= 32
  require caller == owner
  owner = newOwner

def withdraw(): # not payable
  require caller == owner
  call owner with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def tokenFallback(address _from, uint256 _value, bytes _data): # not payable
  require calldata.size - 4 >= 96
  require _data <= unknown10000000()
  require _data + 36 <= calldata.size
  require _data.length <= unknown10000000() and _data + _data.length + 36 <= calldata.size

def approve(address spender, uint256 amount): # not payable
  require calldata.size - 4 >= 64
  allowance[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

def transferToken(address _tokenContract, address _transferTo, uint256 _value): # not payable
  require calldata.size - 4 >= 96
  require caller == owner
  require ext_code.size(_tokenContract)
  call _tokenContract.transfer(address recipient, uint256 amount) with:
       gas gas_remaining wei
      args address(_transferTo), _value
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32

def transfer(address _to, uint256 _value, bytes _data): # not payable
  require calldata.size - 4 >= 96
  require _data <= unknown10000000()
  require _data + 36 <= calldata.size
  require _data.length <= unknown10000000() and _data + _data.length + 36 <= calldata.size
  require 0 < _data.length
  mem[ceil32(_data.length) + 128] = 1
  return Mask(8 * -ceil32(_data.length) + _data.length + 32, 0, 0), 
         mem[_data.length + 160 len -_data.length + ceil32(_data.length)]

def transfer(address recipient, uint256 amount): # not payable
  require calldata.size - 4 >= 64
  require recipient
  require amount <= balanceOf[caller]
  require balanceOf[address(recipient)] + amount > balanceOf[address(recipient)]
  balanceOf[caller] -= amount
  balanceOf[recipient] += amount
  if ext_code.hash(recipient) != 0xc5d2460186f7233c927e7db2dcc703c0e500b653ca82273b7bfad8045d85a470:
      if ext_code.hash(recipient):
          require ext_code.size(recipient)
          call recipient.tokenFallback(address _from, uint256 _value, bytes32 _data) with:
               gas gas_remaining wei
              args caller, amount, 0
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)
  return 1

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require calldata.size - 4 >= 96
  require amount <= allowance[address(sender)][caller]
  allowance[address(sender)][caller] -= amount
  require recipient
  require amount <= balanceOf[address(sender)]
  require balanceOf[address(recipient)] + amount > balanceOf[address(recipient)]
  balanceOf[address(sender)] -= amount
  balanceOf[recipient] += amount
  if ext_code.hash(recipient) != 0xc5d2460186f7233c927e7db2dcc703c0e500b653ca82273b7bfad8045d85a470:
      if ext_code.hash(recipient):
          require ext_code.size(recipient)
          call recipient.tokenFallback(address _from, uint256 _value, bytes32 _data) with:
               gas gas_remaining wei
              args caller, amount, 0
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)
  return 1


