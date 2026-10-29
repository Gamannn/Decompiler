# Palkeoramix decompiler. 

def storage:
  stor0 is uint256 at storage 0
  active is uint256 at storage 1
  price is uint256 at storage 2
  used is mapping of uint256 at storage 3

def active(): # not payable
  return active

def price(): # not payable
  return price

def used(address _param1): # not payable
  return used[_param1]

#
#  Regular functions
#

def price(uint256 _count): # not payable
  require caller == 0x67dc443aecece8353fe158e5f562873808f12c11
  price = _count
  return 1

def settings(uint256 _param1, uint256 _param2): # not payable
  require caller == 0x67dc443aecece8353fe158e5f562873808f12c11
  if _param1 > 0:
      stor0 = _param1
  active = _param2
  return 1

def contractbalance(): # not payable
  require ext_code.size(0xfe417d8eef16948ba0301c05f5cba87e2c1c51c8)
  call 0xfe417d8eef16948ba0301c05f5cba87e2c1c51c8.balanceOf(address account) with:
       gas gas_remaining wei
      args this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  return ext_call.return_data[0]

def _fallback(?) payable: # default function
  require active > 0
  require used[caller] != active
  require call.value >= price
  require ext_code.size(0xfe417d8eef16948ba0301c05f5cba87e2c1c51c8)
  call 0xfe417d8eef16948ba0301c05f5cba87e2c1c51c8.balanceOf(address account) with:
       gas gas_remaining wei
      args this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_call.return_data[0]
  require ext_code.size(0xfe417d8eef16948ba0301c05f5cba87e2c1c51c8)
  call 0xfe417d8eef16948ba0301c05f5cba87e2c1c51c8.transfer(address recipient, uint256 amount) with:
       gas gas_remaining wei
      args caller, stor0
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_call.return_data[0]
  used[caller] = active

def withdrawAdmin(): # not payable
  require caller == 0x67dc443aecece8353fe158e5f562873808f12c11
  require ext_code.size(0xfe417d8eef16948ba0301c05f5cba87e2c1c51c8)
  call 0xfe417d8eef16948ba0301c05f5cba87e2c1c51c8.balanceOf(address account) with:
       gas gas_remaining wei
      args this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_call.return_data[0]
  if caller == 0x67dc443aecece8353fe158e5f562873808f12c11:
      require ext_code.size(0xfe417d8eef16948ba0301c05f5cba87e2c1c51c8)
      call 0xfe417d8eef16948ba0301c05f5cba87e2c1c51c8.transfer(address recipient, uint256 amount) with:
           gas gas_remaining wei
          args caller, ext_call.return_data[0]
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      require ext_call.return_data[0]
  if eth.balance(this.address) > 0:
      call caller with:
         value eth.balance(this.address) wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
  return 1


