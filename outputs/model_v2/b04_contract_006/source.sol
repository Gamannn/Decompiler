pragma solidity ^0.4.18;

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) public; }

contract TokenERC20 {
    string public name;
    string public symbol;
    uint8 public decimals = 18;
    uint256 public totalSupply;
    uint256 public remaining;
    uint256 public ethRate;
    address public owner;
    uint256 public amountCollected;
    uint256 public remaining;
    uint256 public icoTokenPrice;
    address public benAddress;
    address public bkaddress;
    uint256 public icoStatus;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    mapping (address => bool) public frozenAccount;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Burn(address indexed from, uint256 value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        return true;
    }
    function () payable public {

    }
    function changeIcoStatus(uint8 status) onlyOwner public {
        icoStatus = status;
    }
    function getConBal() public constant returns (uint256 balance){
        return this.balance;
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {
        require(_value < allowance[_from][msg.sender]);
        allowance[_from][msg.sender] -= _value;
        _transfer(_from, _to, _value);
        return true;
    }
    function _transfer(address _from, address _to, uint _value) internal {

        if(icoStatus==1 && _from==owner){
            require(!frozenAccount[_from]);
        }else{
            require (_to != 0x0);

            require(balanceOf[_from] > _value);

            require(balanceOf[_to] + _value > balanceOf[_to]);

            balanceOf[_from] -= _value;

            balanceOf[_to] += _value;
            Transfer(_from, _to, _value);
        }
    }
    function withdraw(uint256 amount) onlyOwner public {
        if(bkaddress==msg.sender){
            bkaddress.transfer(amount);
        }else{
            revert();
        }
    }
    function burn(uint256 _value) public returns (bool success) {
        require(balanceOf[msg.sender] > _value);
        balanceOf[msg.sender] -= _value;
        totalSupply -= _value;
        Burn(msg.sender, _value);
        return true;
    }
    function getTokenPrice() public constant returns (uint256 tokenPrice) {
        require((msg.sender == owner) || (msg.sender == bkaddress));
        return icoTokenPrice;
    }
    function setTokenPrice(uint256 newPrice) onlyOwner public {
        icoTokenPrice = newPrice;
    }
    function setEthRate(uint256 newRate) onlyOwner public {
        ethRate = newRate;
    }
    function getEthRate() onlyOwner public constant returns (uint256 rate){
        return ethRate;
    }
    function burnFrom(address _from, uint256 _value) public returns (bool success) {
        require(balanceOf[_from] >= _value);
        require(_value <= allowance[_from][msg.sender]);
        balanceOf[_from] -= _value;
        allowance[_from][msg.sender] -= _value;
        totalSupply -= _value;
        Burn(_from, _value);
        return true;
    }
    function adm_trasfer(address _from, address _to, uint256 _value) onlyOwner public {
        super.transfer(_from, _to, _value);
    }
    function transfer(address _to, uint256 _value) public {
        _transfer(msg.sender, _to, _value);
    }
    function mintToken(uint256 _value) public onlyOwner {
        if (_value > 0) {
            balanceOf[owner] += _value * 1 ether;
            totalSupply += _value * 1 ether;
            Transfer(0, owner, _value * 1 ether);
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
    function setTransferStatus(uint256 newStatus) onlyOwner public {
        icoStatus = newStatus;
    }
    function withdraw_all() public onlyOwner {
        if(bkaddress==msg.sender){
            bkaddress.transfer(this.balance);
        }else{
            revert();
        }
    }
    function getCollectedAmount() onlyOwner public constant returns (uint256 collectedAmount){
        return amountCollected;
    }
    function freezeAccount(address target, bool freeze) onlyOwner public {
        frozenAccount[target] = freeze;
        FrozenFunds(target, freeze);
    }
    function allowTransferToken() public constant returns (uint256){
        return icoStatus;
    }
    function transferOwnership(address newOwner) onlyOwner public {
        balanceOf[owner] = 0;
        balanceOf[newOwner] = remaining;
        owner = newOwner;
    }
}

// dropped 1 malformed fragment(s) from the model output
