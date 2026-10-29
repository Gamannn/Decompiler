# Palkeoramix decompiler. 

def storage:
  stor0 is address at storage 0

def _fallback(?) payable: # default function
  revert

def buyTicket() payable: 
  if ext_code.size(caller):
      revert with 0, 'sorry humans only'
  if 10^15 != call.value:
      revert with 0, 'please use right buy value'
  log BuyTicket(address plyr=caller)

def take(address _from, uint256 _value): # not payable
  if stor0 != caller:
      revert with 0, 'only for admin'
  call _from with:
     value _value wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def bigAward(address addr, uint256 value, uint256 num): # not payable
  if stor0 != caller:
      revert with 0, 'only for admin'
  call addr with:
     value value wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  log BigAward(
        address plyr=addr,
        uint256 value=value,
        uint256 num=num)

def shardAward(address addr, uint256 value, uint256 num): # not payable
  if stor0 != caller:
      revert with 0, 'only for admin'
  call addr with:
     value value wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  log SharedAward(
        address plyr=addr,
        uint256 value=value,
        uint256 num=num)

def withdraw(address _address, uint256 amount, uint256 _amountHB): # not payable
  if stor0 != caller:
      revert with 0, 'only for admin'
  call _address with:
     value amount wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  log Withdraw(
        address user=_address,
        uint256 pid=amount,
        uint256 amount=_amountHB)


