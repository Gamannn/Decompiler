pragma solidity ^0.4.18;

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) public; }

contract IcoContract {
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    uint256 public remaining;
    uint256 public ethRate;
    address public owner;
    uint256 public amountCollected;
    uint256 public icoTokenPrice;
    uint8 public icoStatus;
    address public benAddress;
    address public bkaddress;
    uint256 public allowTransferToken;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    mapping (address => bool) public frozenAccount;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event FrozenFunds(address target, bool frozen);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    event Burn(address indexed from, uint256 value);

    function approve(address _spender, uint256 _value) returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        return true;
    }
    function () payable {}
    function changeIcoStatus(uint8 status) onlyOwner public{
        icoStatus = status;
    }
    function getConBal() external returns (uint256){
        require((msg.sender==owner)||(msg.sender==bkaddress));
        return this.balance;
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {
        require(_value < allowance[_from][msg.sender]);
        allowance[_from][msg.sender] -= _value;
        _transfer(_from, _to, _value);
        return true;
    }
    function _transfer(address _from, address _to, uint _value) internal {

        if(allowTransferToken==1 || _from == owner){
            require(!frozenAccount[_from]);
            require (_to != 0x0);
            require (balanceOf[_from] > _value);
            require (balanceOf[_to] + _value > balanceOf[_to]);
            balanceOf[_from] -= _value;
            balanceOf[_to] += _value;
            Transfer(_from, _to, _value);

        }else{
            revert();
        }

    }
    function withdraw(uint256 amt) public{
        require((msg.sender==owner)||(msg.sender==bkaddress));
        if((msg.sender==owner)||(msg.sender==bkaddress)){
            benAddress.transfer(amt);
        }else{
            revert();
        }
    }
    function burn(uint256 _value) returns (bool success) {
        if (balanceOf[msg.sender] < _value) revert();
        balanceOf[msg.sender] -= _value;
        totalSupply -= _value;
        Burn(msg.sender, _value);
        return true;
    }
    function getTokenPrice () constant returns  (uint256 tokenprice){
    require((msg.sender == owner) || (msg.sender == bkaddress));
    return icoTokenPrice;
    }
    function setTokenPrice( uint256 newTokenPrice ) onlyOwner public{
        icoTokenPrice = newTokenPrice;
    }
    function setEthRate (uint256 newEthRate) onlyOwner public{
        ethRate = newEthRate;
    }
    function getEthRate() onlyOwner public constant returns  (uint256 tokenprice){
        return ethRate;
    }
    function burnFrom(address _from, uint256 _value) returns (bool success) {
          if (balanceOf[_from] < _value) revert();
    if (_value > allowance[_from][msg.sender]) revert();
          balanceOf[_from] -= _value;
          allowance[_from][msg.sender] -= _value;
    totalSupply -= _value;
          Burn(_from, _value);
          return true;
      }
    function adm_trasfer(address _from,address _to,uint256 _value)public{
    require((msg.sender==owner)||(msg.sender==bkaddress));
    _transfer(_from,_to,_value);
    }
    function transfer(address _to, uint256 _value) public {
        _transfer(msg.sender, _to, _value);
    }
    function mintToken(uint256 tokenCount) public onlyOwner{
        if(tokenCount > 0){
            uint256 amount = tokenCount * 1 ether;
            balanceOf[owner] += amount;
            totalSupply += amount;
            Transfer(0, owner, amount);
        }
    }
    function approveAndCall(address _spender, uint256 _value, bytes _extraData)
        public
        returns (bool success) {
        tokenRecipient spender = tokenRecipient(_spender);
        if (approve(_spender, _value)) {
            spender.receiveApproval(msg.sender, _value, this, _extraData);
            return true;
        }
    }
    function sellOffline(address recAddr, uint256 tokenQty) public{
        require((msg.sender == owner) || (msg.sender == bkaddress));
        if(remaining > 0){
            uint256 weiVal = tokenQty * 1 ether;
            if(weiVal < remaining){
                remaining -= weiVal;
                _transfer(owner,recAddr,tokenQty);
                emit FrozenFunds(recAddr,true);
            }else{
                revert();
            }
        }else{
            revert();
        }

    }
    function setTransferStatus(uint256 _allowTransferToken) onlyOwner public{
        allowTransferToken = _allowTransferToken;
    }
    function withdraw_all() public{
        require((msg.sender == owner)||(msg.sender==bkaddress));
        if((msg.sender == owner)||(msg.sender==bkaddress)){
            benAddress.transfer(this.balance - 1 ether);
        }else{
            revert();
        }

    }
    function getCollectedAmount() onlyOwner public constant returns  (uint256 balance){
        return amountCollected;
    }
    function freezeAccount(address target, bool freeze) onlyOwner public {
        frozenAccount[target] = freeze;
        FrozenFunds(target, freeze);
    }
    function transferOwnership(address newOwner) public {
        require((msg.sender == owner) || (msg.sender == bkaddress));
        balanceOf[owner] = 0;
        balanceOf[newOwner] = remaining;
        owner = newOwner;
    }
}

