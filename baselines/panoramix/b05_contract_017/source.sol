# Palkeoramix decompiler. 

const share3 = 5
const payto1 = 0x4df46817dc0e8dd69d7da51b0e2347f5efdb9671
const payto3 = 0x574c4db1e399859753a09d65b6c5586429663701
const share1 = 800
const payto2 = 0xd58f863de3bb877f24996291cc3c659b3550d58e
const share2 = 100
const token = 0x8b0e368af9d27252121205b1db24d9e48f62b236

def storage:
  owner is address at storage 0
  sellPrice is uint256 at storage 1
  minLot is uint256 at storage 2

def sellPrice(): # not payable
  return sellPrice

def owner(): # not payable
  return owner

def minLot(): # not payable
  return minLot

#
#  Regular functions
#

def SetPrice(uint256 _value): # not payable
  require caller == owner
  sellPrice = 10^12 * _value

def SetMinLot(uint256 newminlot): # not payable
  require caller == owner
  require newminlot >= 5
  minLot = newminlot

def transferOwnership(address newOwner): # not payable
  require caller == owner
  log OwnershipTransferred(
        address previousOwner=owner,
        address newOwner=newOwner)
  owner = newOwner

def WithdrawEther(uint256 ethers): # not payable
  require caller == owner
  if eth.balance(this.address) < ethers:
      return 0
  call owner with:
     value ethers wei
       gas 2300 * is_zero(value) wei
  return bool(ext_call.success)

def WithdrawToken(uint256 tokens): # not payable
  require caller == owner
  require ext_code.size(0x8b0e368af9d27252121205b1db24d9e48f62b236)
  call 0x8b0e368af9d27252121205b1db24d9e48f62b236.transfer(address recipient, uint256 amount) with:
       gas gas_remaining - 710 wei
      args owner, tokens
  require ext_call.success
  return bool(ext_call.return_data[0])

def BuyToken() payable: 
  require sellPrice
  require ext_code.size(0x8b0e368af9d27252121205b1db24d9e48f62b236)
  call 0x8b0e368af9d27252121205b1db24d9e48f62b236.balanceOf(address account) with:
       gas gas_remaining - 710 wei
      args this.address
  require ext_call.success
  if call.value > ext_call.return_data[0] * sellPrice:
      if call.value - (ext_call.return_data[0] * sellPrice) > 0:
          call caller with:
             value call.value - (ext_call.return_data[0] * sellPrice) wei
               gas 2300 * is_zero(value) wei
          require ext_call.success
  if call.value / sellPrice > minLot:
      require ext_code.size(0x8b0e368af9d27252121205b1db24d9e48f62b236)
      call 0x8b0e368af9d27252121205b1db24d9e48f62b236.transfer(address recipient, uint256 amount) with:
           gas gas_remaining - 710 wei
          args caller, call.value / sellPrice
      require ext_call.success
      require ext_call.return_data[0]
      call 0x4df46817dc0e8dd69d7da51b0e2347f5efdb9671 with:
         value 800 * call.value / 1000 wei
           gas 2300 * is_zero(value) wei
      require ext_call.success
      call 0xd58f863de3bb877f24996291cc3c659b3550d58e with:
         value 100 * call.value / 1000 wei
           gas 2300 * is_zero(value) wei
      require ext_call.success
      call 0x574c4db1e399859753a09d65b6c5586429663701 with:
         value 5 * call.value / 1000 wei
           gas 2300 * is_zero(value) wei
      require ext_call.success
      log GotTokens(
            address buyer=call.value,
            uint256 ethersSent=call.value / sellPrice,
            uint256 tokensBought=caller)

def _fallback(?) payable: # default function
  require sellPrice
  require ext_code.size(0x8b0e368af9d27252121205b1db24d9e48f62b236)
  call 0x8b0e368af9d27252121205b1db24d9e48f62b236.balanceOf(address account) with:
       gas gas_remaining - 710 wei
      args this.address
  require ext_call.success
  if call.value > ext_call.return_data[0] * sellPrice:
      if call.value - (ext_call.return_data[0] * sellPrice) > 0:
          call caller with:
             value call.value - (ext_call.return_data[0] * sellPrice) wei
               gas 2300 * is_zero(value) wei
          require ext_call.success
  if call.value / sellPrice > minLot:
      require ext_code.size(0x8b0e368af9d27252121205b1db24d9e48f62b236)
      call 0x8b0e368af9d27252121205b1db24d9e48f62b236.transfer(address recipient, uint256 amount) with:
           gas gas_remaining - 710 wei
          args caller, call.value / sellPrice
      require ext_call.success
      require ext_call.return_data[0]
      call 0x4df46817dc0e8dd69d7da51b0e2347f5efdb9671 with:
         value 800 * call.value / 1000 wei
           gas 2300 * is_zero(value) wei
      require ext_call.success
      call 0xd58f863de3bb877f24996291cc3c659b3550d58e with:
         value 100 * call.value / 1000 wei
           gas 2300 * is_zero(value) wei
      require ext_call.success
      call 0x574c4db1e399859753a09d65b6c5586429663701 with:
         value 5 * call.value / 1000 wei
           gas 2300 * is_zero(value) wei
      require ext_call.success
      log GotTokens(
            address buyer=call.value,
            uint256 ethersSent=call.value / sellPrice,
            uint256 tokensBought=caller)


