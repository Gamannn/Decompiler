# Palkeoramix decompiler. 

def storage:
  theENSAddress is address at storage 0
  defaultResolverAddress is address at storage 1
  myRootNode is uint256 at storage 2
  beneficiaryAddress is address at storage 3
  namefee is uint256 at storage 4
  namekeyfee is uint256 at storage 5
  topicfee is uint256 at storage 6

def theENS(): # not payable
  return theENSAddress

def beneficiary(): # not payable
  return beneficiaryAddress

def namekeyfee(): # not payable
  return namekeyfee

def namefee(): # not payable
  return namefee

def defaultResolver(): # not payable
  return defaultResolverAddress

def topicfee(): # not payable
  return topicfee

def myRootNode(): # not payable
  return myRootNode

#
#  Regular functions
#

def _fallback(?) payable: # default function
  stop

def setNameFee(uint256 _nameFee): # not payable
  require calldata.size - 4 >= 32
  require caller == beneficiaryAddress
  namefee = _nameFee

def setTopicFee(uint256 _newfee): # not payable
  require calldata.size - 4 >= 32
  require caller == beneficiaryAddress
  topicfee = _newfee

def setNameKeyFee(uint256 _newfee): # not payable
  require calldata.size - 4 >= 32
  require caller == beneficiaryAddress
  namekeyfee = _newfee

def setResolver(address resolver): # not payable
  require calldata.size - 4 >= 32
  require caller == beneficiaryAddress
  defaultResolverAddress = resolver

def changeBeneficiary(address _beneficiary): # not payable
  require calldata.size - 4 >= 32
  require caller == beneficiaryAddress
  beneficiaryAddress = _beneficiary

def sweepEther(): # not payable
  call beneficiaryAddress with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def changeDomainOwner(address _to): # not payable
  require calldata.size - 4 >= 32
  require caller == beneficiaryAddress
  require ext_code.size(theENSAddress)
  call theENSAddress.setOwner(bytes32 node, address owner) with:
       gas gas_remaining wei
      args myRootNode, _to
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def sweepToken(address token): # not payable
  require calldata.size - 4 >= 32
  require ext_code.size(token)
  static call token.balanceOf(address account) with:
          gas gas_remaining wei
         args this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(token)
  call token.transfer(address recipient, uint256 amount) with:
       gas gas_remaining wei
      args beneficiaryAddress, ext_call.return_data[0]
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32

def registerLabel(string _label, address _owner) payable: 
  require calldata.size - 4 >= 64
  require _label <= unknown10000000()
  require _label + 36 <= calldata.size
  require _label.length <= unknown10000000() and _label + _label.length + 36 <= calldata.size
  require call.value >= namefee
  mem[ceil32(_label.length) + 160 len floor32(_label.length)] = call.data[_label + 36 len floor32(_label.length)]
  mem[ceil32(_label.length) + floor32(_label.length) + 160] = 256^(-(_label.length % 32) + 32) - 1 and mem[ceil32(_label.length) + floor32(_label.length) + 160] or call.data[_label + floor32(_label.length) + 36 len _label.length % 32], Mask(8 * -(_label.length % 32) + 32, -(8 * -(_label.length % 32) + 32) + 256, 0) << (8 * -(_label.length % 32) + 32) - 256 and !(256^(-(_label.length % 32) + 32) - 1)
  mem[ceil32(_label.length) + 128] = _label.length
  _73 = sha3(mem[ceil32(_label.length) + 160 len Mask(8 * -ceil32(_label.length) + _label.length + 32, 0, 0), mem[_label.length + 160 len -_label.length + ceil32(_label.length)]])
  mem[ceil32(_label.length) + _label.length + 260] = sha3(myRootNode, sha3(mem[ceil32(_label.length) + 160 len Mask(8 * -ceil32(_label.length) + _label.length + 32, 0, 0), mem[_label.length + 160 len -_label.length + ceil32(_label.length)]]))
  require ext_code.size(theENSAddress)
  static call theENSAddress.owner(bytes32 node) with:
          gas gas_remaining wei
         args sha3(myRootNode, _73)
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if ext_call.return_data[12 len 20]:
      require caller == ext_call.return_data[12 len 20]
  mem[ceil32(_label.length) + _label.length + 288 len floor32(_label.length)] = call.data[_label + 36 len floor32(_label.length)]
  mem[ceil32(_label.length) + _label.length + floor32(_label.length) + 288] = 256^(-(_label.length % 32) + 32) - 1 and mem[ceil32(_label.length) + _label.length + floor32(_label.length) + 288] or call.data[_label + floor32(_label.length) + 36 len _label.length % 32], Mask(8 * -(_label.length % 32) + 32, -(8 * -(_label.length % 32) + 32) + 256, 0) << (8 * -(_label.length % 32) + 32) - 256 and !(256^(-(_label.length % 32) + 32) - 1)
  mem[ceil32(_label.length) + (2 * _label.length) + 292] = myRootNode
  mem[ceil32(_label.length) + (2 * _label.length) + 324] = sha3(call.data[_label + 36 len floor32(_label.length)], mem[ceil32(_label.length) + _label.length + floor32(_label.length) + 288 len _label.length % 32])
  mem[ceil32(_label.length) + (2 * _label.length) + 356] = this.address
  require ext_code.size(theENSAddress)
  call theENSAddress.setSubnodeOwner(bytes32 node, bytes32 label, address owner) with:
       gas gas_remaining wei
      args myRootNode, sha3(call.data[_label + 36 len floor32(_label.length)], mem[ceil32(_label.length) + _label.length + floor32(_label.length) + 288 len _label.length % 32]), this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  mem[ceil32(_label.length) + (2 * _label.length) + 320 len floor32(_label.length)] = call.data[_label + 36 len floor32(_label.length)]
  mem[ceil32(_label.length) + (2 * _label.length) + floor32(_label.length) + 320] = 256^(-(_label.length % 32) + 32) - 1 and mem[ceil32(_label.length) + (2 * _label.length) + floor32(_label.length) + 320] or call.data[_label + floor32(_label.length) + 36 len _label.length % 32], Mask(8 * -(_label.length % 32) + 32, -(8 * -(_label.length % 32) + 32) + 256, 0) << (8 * -(_label.length % 32) + 32) - 256 and !(256^(-(_label.length % 32) + 32) - 1)
  mem[ceil32(_label.length) + (4 * _label.length) + 352] = myRootNode
  mem[ceil32(_label.length) + (4 * _label.length) + 384] = sha3(mem[ceil32(_label.length) + (2 * _label.length) + 320 len _label.length])
  require ext_code.size(defaultResolverAddress)
  call defaultResolverAddress.setAddr(bytes32 node, address a) with:
       gas gas_remaining wei
      args sha3(myRootNode, sha3(mem[ceil32(_label.length) + (2 * _label.length) + 320 len _label.length])), _owner
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  mem[ceil32(_label.length) + (4 * _label.length) + 452] = sha3(call.data[_label + 36 len floor32(_label.length)], mem[ceil32(_label.length) + _label.length + floor32(_label.length) + 288 len _label.length % 32])
  mem[ceil32(_label.length) + (4 * _label.length) + 484] = _owner
  require ext_code.size(theENSAddress)
  call theENSAddress.setSubnodeOwner(bytes32 node, bytes32 label, address owner) with:
       gas gas_remaining wei
      args myRootNode, sha3(call.data[_label + 36 len floor32(_label.length)], mem[ceil32(_label.length) + _label.length + floor32(_label.length) + 288 len _label.length % 32]), _owner
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  log LabelRegistered(
        string label=Array(len=_label.length, data=_label[all]),
        address owner=_owner)

def registerTopic(string _topic, address _owner) payable: 
  require calldata.size - 4 >= 64
  require _topic <= unknown10000000()
  require _topic + 36 <= calldata.size
  require _topic.length <= unknown10000000() and _topic + _topic.length + 36 <= calldata.size
  require call.value >= topicfee
  mem[ceil32(_topic.length) + 160 len floor32(_topic.length)] = call.data[_topic + 36 len floor32(_topic.length)]
  mem[ceil32(_topic.length) + floor32(_topic.length) + 160] = 256^(-(_topic.length % 32) + 32) - 1 and mem[ceil32(_topic.length) + floor32(_topic.length) + 160] or call.data[_topic + floor32(_topic.length) + 36 len _topic.length % 32], Mask(8 * -(_topic.length % 32) + 32, -(8 * -(_topic.length % 32) + 32) + 256, 0) << (8 * -(_topic.length % 32) + 32) - 256 and !(256^(-(_topic.length % 32) + 32) - 1)
  mem[ceil32(_topic.length) + 128] = _topic.length
  _73 = sha3(mem[ceil32(_topic.length) + 160 len Mask(8 * -ceil32(_topic.length) + _topic.length + 32, 0, 0), mem[_topic.length + 160 len -_topic.length + ceil32(_topic.length)]])
  mem[ceil32(_topic.length) + _topic.length + 260] = sha3(myRootNode, sha3(mem[ceil32(_topic.length) + 160 len Mask(8 * -ceil32(_topic.length) + _topic.length + 32, 0, 0), mem[_topic.length + 160 len -_topic.length + ceil32(_topic.length)]]))
  require ext_code.size(theENSAddress)
  static call theENSAddress.owner(bytes32 node) with:
          gas gas_remaining wei
         args sha3(myRootNode, _73)
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if ext_call.return_data[12 len 20]:
      require caller == ext_call.return_data[12 len 20]
  mem[ceil32(_topic.length) + _topic.length + 288 len floor32(_topic.length)] = call.data[_topic + 36 len floor32(_topic.length)]
  mem[ceil32(_topic.length) + _topic.length + floor32(_topic.length) + 288] = 256^(-(_topic.length % 32) + 32) - 1 and mem[ceil32(_topic.length) + _topic.length + floor32(_topic.length) + 288] or call.data[_topic + floor32(_topic.length) + 36 len _topic.length % 32], Mask(8 * -(_topic.length % 32) + 32, -(8 * -(_topic.length % 32) + 32) + 256, 0) << (8 * -(_topic.length % 32) + 32) - 256 and !(256^(-(_topic.length % 32) + 32) - 1)
  mem[ceil32(_topic.length) + (2 * _topic.length) + 292] = myRootNode
  mem[ceil32(_topic.length) + (2 * _topic.length) + 324] = sha3(call.data[_topic + 36 len floor32(_topic.length)], mem[ceil32(_topic.length) + _topic.length + floor32(_topic.length) + 288 len _topic.length % 32])
  mem[ceil32(_topic.length) + (2 * _topic.length) + 356] = this.address
  require ext_code.size(theENSAddress)
  call theENSAddress.setSubnodeOwner(bytes32 node, bytes32 label, address owner) with:
       gas gas_remaining wei
      args myRootNode, sha3(call.data[_topic + 36 len floor32(_topic.length)], mem[ceil32(_topic.length) + _topic.length + floor32(_topic.length) + 288 len _topic.length % 32]), this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  mem[ceil32(_topic.length) + (2 * _topic.length) + 320 len floor32(_topic.length)] = call.data[_topic + 36 len floor32(_topic.length)]
  mem[ceil32(_topic.length) + (2 * _topic.length) + floor32(_topic.length) + 320] = 256^(-(_topic.length % 32) + 32) - 1 and mem[ceil32(_topic.length) + (2 * _topic.length) + floor32(_topic.length) + 320] or call.data[_topic + floor32(_topic.length) + 36 len _topic.length % 32], Mask(8 * -(_topic.length % 32) + 32, -(8 * -(_topic.length % 32) + 32) + 256, 0) << (8 * -(_topic.length % 32) + 32) - 256 and !(256^(-(_topic.length % 32) + 32) - 1)
  mem[ceil32(_topic.length) + (4 * _topic.length) + 352] = myRootNode
  mem[ceil32(_topic.length) + (4 * _topic.length) + 384] = sha3(mem[ceil32(_topic.length) + (2 * _topic.length) + 320 len _topic.length])
  require ext_code.size(defaultResolverAddress)
  call defaultResolverAddress.setAddr(bytes32 node, address a) with:
       gas gas_remaining wei
      args sha3(myRootNode, sha3(mem[ceil32(_topic.length) + (2 * _topic.length) + 320 len _topic.length])), _owner
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  mem[ceil32(_topic.length) + (4 * _topic.length) + 452] = sha3(call.data[_topic + 36 len floor32(_topic.length)], mem[ceil32(_topic.length) + _topic.length + floor32(_topic.length) + 288 len _topic.length % 32])
  mem[ceil32(_topic.length) + (4 * _topic.length) + 484] = _owner
  require ext_code.size(theENSAddress)
  call theENSAddress.setSubnodeOwner(bytes32 node, bytes32 label, address owner) with:
       gas gas_remaining wei
      args myRootNode, sha3(call.data[_topic + 36 len floor32(_topic.length)], mem[ceil32(_topic.length) + _topic.length + floor32(_topic.length) + 288 len _topic.length % 32]), _owner
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  log TopicRegistered(
        string topic=Array(len=_topic.length, data=_topic[all]),
        address owner=_owner)

def registerLabelAndKey(string _label, bytes32 _x, bytes32 _y, address _owner) payable: 
  require calldata.size - 4 >= 128
  require _label <= unknown10000000()
  require _label + 36 <= calldata.size
  require _label.length <= unknown10000000() and _label + _label.length + 36 <= calldata.size
  require call.value >= namekeyfee
  mem[ceil32(_label.length) + 160 len floor32(_label.length)] = call.data[_label + 36 len floor32(_label.length)]
  mem[ceil32(_label.length) + floor32(_label.length) + 160] = 256^(-(_label.length % 32) + 32) - 1 and mem[ceil32(_label.length) + floor32(_label.length) + 160] or call.data[_label + floor32(_label.length) + 36 len _label.length % 32], Mask(8 * -(_label.length % 32) + 32, -(8 * -(_label.length % 32) + 32) + 256, 0) << (8 * -(_label.length % 32) + 32) - 256 and !(256^(-(_label.length % 32) + 32) - 1)
  mem[ceil32(_label.length) + 128] = _label.length
  _101 = sha3(mem[ceil32(_label.length) + 160 len Mask(8 * -ceil32(_label.length) + _label.length + 32, 0, 0), mem[_label.length + 160 len -_label.length + ceil32(_label.length)]])
  mem[ceil32(_label.length) + _label.length + 260] = sha3(myRootNode, sha3(mem[ceil32(_label.length) + 160 len Mask(8 * -ceil32(_label.length) + _label.length + 32, 0, 0), mem[_label.length + 160 len -_label.length + ceil32(_label.length)]]))
  require ext_code.size(theENSAddress)
  static call theENSAddress.owner(bytes32 node) with:
          gas gas_remaining wei
         args sha3(myRootNode, _101)
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if not ext_call.return_data[12 len 20]:
      mem[ceil32(_label.length) + _label.length + 288 len floor32(_label.length)] = call.data[_label + 36 len floor32(_label.length)]
      mem[ceil32(_label.length) + _label.length + floor32(_label.length) + 288] = 256^(-(_label.length % 32) + 32) - 1 and mem[ceil32(_label.length) + _label.length + floor32(_label.length) + 288] or call.data[_label + floor32(_label.length) + 36 len _label.length % 32], Mask(8 * -(_label.length % 32) + 32, -(8 * -(_label.length % 32) + 32) + 256, 0) << (8 * -(_label.length % 32) + 32) - 256 and !(256^(-(_label.length % 32) + 32) - 1)
      mem[ceil32(_label.length) + (2 * _label.length) + 292] = myRootNode
      mem[ceil32(_label.length) + (2 * _label.length) + 324] = sha3(call.data[_label + 36 len floor32(_label.length)], mem[ceil32(_label.length) + _label.length + floor32(_label.length) + 288 len _label.length % 32])
      mem[ceil32(_label.length) + (2 * _label.length) + 356] = this.address
      require ext_code.size(theENSAddress)
      call theENSAddress.setSubnodeOwner(bytes32 node, bytes32 label, address owner) with:
           gas gas_remaining wei
          args myRootNode, sha3(call.data[_label + 36 len floor32(_label.length)], mem[ceil32(_label.length) + _label.length + floor32(_label.length) + 288 len _label.length % 32]), this.address
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      mem[ceil32(_label.length) + (2 * _label.length) + 320 len floor32(_label.length)] = call.data[_label + 36 len floor32(_label.length)]
      mem[ceil32(_label.length) + (2 * _label.length) + floor32(_label.length) + 320] = 256^(-(_label.length % 32) + 32) - 1 and mem[ceil32(_label.length) + (2 * _label.length) + floor32(_label.length) + 320] or call.data[_label + floor32(_label.length) + 36 len _label.length % 32], Mask(8 * -(_label.length % 32) + 32, -(8 * -(_label.length % 32) + 32) + 256, 0) << (8 * -(_label.length % 32) + 32) - 256 and !(256^(-(_label.length % 32) + 32) - 1)
      mem[ceil32(_label.length) + (4 * _label.length) + 352] = myRootNode
      mem[ceil32(_label.length) + (4 * _label.length) + 384] = sha3(mem[ceil32(_label.length) + (2 * _label.length) + 320 len _label.length])
      mem[ceil32(_label.length) + (4 * _label.length) + 452] = _owner
      require ext_code.size(defaultResolverAddress)
      call defaultResolverAddress.setAddr(bytes32 node, address a) with:
           gas gas_remaining wei
          args sha3(myRootNode, sha3(mem[ceil32(_label.length) + (2 * _label.length) + 320 len _label.length])), _owner
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      mem[ceil32(_label.length) + (4 * _label.length) + 448 len _label.length] = _label[all]
      mem[(2 * ceil32(_label.length)) + (4 * _label.length) + 480 len floor32(_label.length)] = call.data[_label + 36 len floor32(_label.length)]
      mem[(2 * ceil32(_label.length)) + (4 * _label.length) + floor32(_label.length) + 480] = 256^(-(_label.length % 32) + 32) - 1 and mem[(2 * ceil32(_label.length)) + (4 * _label.length) + floor32(_label.length) + 480] or call.data[_label + floor32(_label.length) + 36 len _label.length % 32], Mask(8 * -(_label.length % 32) + 32, -(8 * -(_label.length % 32) + 32) + 256, 0) << (8 * -(_label.length % 32) + 32) - 256 and !(256^(-(_label.length % 32) + 32) - 1)
      require ext_code.size(defaultResolverAddress)
      call defaultResolverAddress.setPubkey(bytes32 node, bytes32 x, bytes32 y) with:
           gas gas_remaining wei
          args sha3(myRootNode, sha3(mem[(2 * ceil32(_label.length)) + (4 * _label.length) + 480 len Mask(8 * -ceil32(_label.length) + _label.length + 32, 0, 0), mem[ceil32(_label.length) + (5 * _label.length) + 480 len -_label.length + ceil32(_label.length)]])), _x, _y
  else:
      require caller == ext_call.return_data[12 len 20]
      mem[ceil32(_label.length) + _label.length + 288 len floor32(_label.length)] = call.data[_label + 36 len floor32(_label.length)]
      mem[ceil32(_label.length) + _label.length + floor32(_label.length) + 288] = 256^(-(_label.length % 32) + 32) - 1 and mem[ceil32(_label.length) + _label.length + floor32(_label.length) + 288] or call.data[_label + floor32(_label.length) + 36 len _label.length % 32], Mask(8 * -(_label.length % 32) + 32, -(8 * -(_label.length % 32) + 32) + 256, 0) << (8 * -(_label.length % 32) + 32) - 256 and !(256^(-(_label.length % 32) + 32) - 1)
      mem[ceil32(_label.length) + (2 * _label.length) + 292] = myRootNode
      mem[ceil32(_label.length) + (2 * _label.length) + 324] = sha3(call.data[_label + 36 len floor32(_label.length)], mem[ceil32(_label.length) + _label.length + floor32(_label.length) + 288 len _label.length % 32])
      mem[ceil32(_label.length) + (2 * _label.length) + 356] = this.address
      require ext_code.size(theENSAddress)
      call theENSAddress.setSubnodeOwner(bytes32 node, bytes32 label, address owner) with:
           gas gas_remaining wei
          args myRootNode, sha3(call.data[_label + 36 len floor32(_label.length)], mem[ceil32(_label.length) + _label.length + floor32(_label.length) + 288 len _label.length % 32]), this.address
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      mem[ceil32(_label.length) + (2 * _label.length) + 320 len floor32(_label.length)] = call.data[_label + 36 len floor32(_label.length)]
      mem[ceil32(_label.length) + (2 * _label.length) + floor32(_label.length) + 320] = 256^(-(_label.length % 32) + 32) - 1 and mem[ceil32(_label.length) + (2 * _label.length) + floor32(_label.length) + 320] or call.data[_label + floor32(_label.length) + 36 len _label.length % 32], Mask(8 * -(_label.length % 32) + 32, -(8 * -(_label.length % 32) + 32) + 256, 0) << (8 * -(_label.length % 32) + 32) - 256 and !(256^(-(_label.length % 32) + 32) - 1)
      mem[ceil32(_label.length) + (4 * _label.length) + 352] = myRootNode
      mem[ceil32(_label.length) + (4 * _label.length) + 384] = sha3(mem[ceil32(_label.length) + (2 * _label.length) + 320 len _label.length])
      mem[ceil32(_label.length) + (4 * _label.length) + 420] = sha3(myRootNode, sha3(mem[ceil32(_label.length) + (2 * _label.length) + 320 len _label.length]))
      mem[ceil32(_label.length) + (4 * _label.length) + 452] = _owner
      require ext_code.size(defaultResolverAddress)
      call defaultResolverAddress.setAddr(bytes32 node, address a) with:
           gas gas_remaining wei
          args sha3(myRootNode, sha3(mem[ceil32(_label.length) + (2 * _label.length) + 320 len _label.length])), _owner
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      mem[ceil32(_label.length) + (4 * _label.length) + 448 len _label.length] = _label[all]
      mem[(2 * ceil32(_label.length)) + (4 * _label.length) + 480 len floor32(_label.length)] = call.data[_label + 36 len floor32(_label.length)]
      mem[(2 * ceil32(_label.length)) + (4 * _label.length) + floor32(_label.length) + 480] = 256^(-(_label.length % 32) + 32) - 1 and mem[(2 * ceil32(_label.length)) + (4 * _label.length) + floor32(_label.length) + 480] or call.data[_label + floor32(_label.length) + 36 len _label.length % 32], Mask(8 * -(_label.length % 32) + 32, -(8 * -(_label.length % 32) + 32) + 256, 0) << (8 * -(_label.length % 32) + 32) - 256 and !(256^(-(_label.length % 32) + 32) - 1)
      require ext_code.size(defaultResolverAddress)
      call defaultResolverAddress.setPubkey(bytes32 node, bytes32 x, bytes32 y) with:
           gas gas_remaining wei
          args sha3(myRootNode, sha3(mem[(2 * ceil32(_label.length)) + (4 * _label.length) + 480 len _label.length])), _x, _y
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require ext_code.size(theENSAddress)
  call theENSAddress.setSubnodeOwner(bytes32 node, bytes32 label, address owner) with:
       gas gas_remaining wei
      args myRootNode, sha3(call.data[_label + 36 len floor32(_label.length)], mem[ceil32(_label.length) + _label.length + floor32(_label.length) + 288 len _label.length % 32]), _owner
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  log LabelRegistered(
        string label=Array(len=_label.length, data=_label[all]),
        address owner=_owner)


