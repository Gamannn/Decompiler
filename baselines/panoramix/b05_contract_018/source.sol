# Palkeoramix decompiler. 

def storage:
  stor0 is uint8 at storage 0
  stor0 is address at storage 0 offset 8

def selfDestruct(address _successor): # not payable
  require address(stor0.field_8) == caller
  require uint8(stor0.field_0)
  selfdestruct(_successor)

def _fallback(?) payable: # default function
  stop

def receiveEther() payable: 
  log LogEtherReceived(
        address fromWhere=caller,
        uint256 howMuch=call.value,
        uint256 atTime=block.timestamp)

def setEtheraffle(address _newAddr): # not payable
  require address(stor0.field_8) == caller
  address(stor0.field_8) = _newAddr

def upgrade(address new_address): # not payable
  require address(stor0.field_8) == caller
  uint8(stor0.field_0) = 1
  log LogUpgrade(
        address toWhere=address(new_address),
        uint256 amountTransferred=eth.balance(this.address),
        uint256 atTime=block.timestamp)
  require ext_code.size(new_address)
  call new_address.receiveEther() with:
     value eth.balance(this.address) wei
       gas gas_remaining wei
  require ext_call.success


