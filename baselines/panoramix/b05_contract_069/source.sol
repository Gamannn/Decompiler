# Palkeoramix decompiler. 

def storage:
  developerAddress is address at storage 0
  saleAddress is address at storage 1
  tokenAddress is address at storage 2

def sale(): # not payable
  return saleAddress

def developer(): # not payable
  return developerAddress

def token(): # not payable
  return tokenAddress

#
#  Regular functions
#

def _fallback(?) payable: # default function
  stop

def set_addresses(address _sale, address _token): # not payable
  require developerAddress == caller
  saleAddress = _sale
  tokenAddress = _token

def buy(): # not payable
  require saleAddress
  call saleAddress with:
     value eth.balance(this.address) wei
       gas gas_remaining - 34710 wei
  require ext_call.success

def withdrawETH(): # not payable
  require developerAddress == caller
  call developerAddress with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def buyWithFunction(bytes4 methodId): # not payable
  require saleAddress
  call saleAddress with:
     funct methodId
     value eth.balance(this.address) wei
       gas gas_remaining - 34710 wei
  require ext_call.success

def buyWithAddress(address _ICO): # not payable
  require developerAddress == caller
  require _ICO
  call _ICO with:
     value eth.balance(this.address) wei
       gas gas_remaining - 34710 wei
  require ext_call.success

def buyWithAddressAndFunction(address _ICO, bytes4 methodId): # not payable
  require developerAddress == caller
  require _ICO
  call _ICO with:
     funct methodId
     value eth.balance(this.address) wei
       gas gas_remaining - 34710 wei
  require ext_call.success

def withdrawToken(address _tokenAddress): # not payable
  require developerAddress == caller
  require ext_code.size(_tokenAddress)
  call _tokenAddress.balanceOf(address account) with:
       gas gas_remaining - 710 wei
      args this.address
  require ext_call.success
  require ext_code.size(tokenAddress)
  call tokenAddress.transfer(address recipient, uint256 amount) with:
       gas gas_remaining - 710 wei
      args developerAddress, ext_call.return_data[0]
  require ext_call.success
  require ext_call.return_data[0]


