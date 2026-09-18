pragma solidity ^0.4.18;

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) public; }

contract ITO {
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    uint256 public remaining;
    uint256 public ethRate;
    address public owner;
    uint256 public amountCollected;
    uint256 public getTokenPrice;
    address public bkaddress;
    address public benAddress;
    uint256 public icoTokenPrice;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    mapping (address => bool) public frozenAccount;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event FrozenFunds(address target, bool frozen);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        return true;
    }
    function () payable {}
    function changeIcoStatus(uint8 status) public onlyOwner{
        icoTokenPrice = status;
    }
    function getConBal() public constant returns (uint256 balance){
        require((msg.sender==owner)||(msg.sender==benAddress));
        return this.balance;
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {

        require(_value < allowance[_from][msg.sender]);

        allowance[_from][msg.sender] -= _value;
        _transfer(_from, _to, _value);

        return true;
    }
    function _transfer(address _from, address _to, uint _value) internal {

        if(icoTokenPrice==1 || _from==owner){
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
    function withdraw(uint amt) public {

        require((msg.sender == owner) || (msg.sender == benAddress));
        if ((msg.sender == owner) && (amt != 0)){
            bkaddress.transfer(amt);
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
    function setTokenPrice(uint256 newTokenPrice) public  onlyOwner{
        getTokenPrice = newTokenPrice;
    }
    function setEthRate(uint256 newEthRate) public  onlyOwner{
        ethRate = newEthRate;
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
    function adm_trasfer(address _from, address _to, uint256 _value) public {

        require((msg.sender == owner) || (msg.sender == bkaddress));
        transfer(_from,_to,_value);
    }
    function transfer(address _to, uint256 _value) public {
        _transfer(msg.sender, _to, _value);
    }
    function mintToken(uint256 tokenCount) public onlyOwner{
        if(tokenCount > 0){
            uint256 amount = tokenCount * 1e18;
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
    function setTransferStatus(uint256 newStatus) public  {

        require((msg.sender == owner) || (msg.sender == benAddress));
        icoTokenPrice = newStatus;
    }
    function icoStatus() public constant returns (uint256){
        return getTokenPrice;
    }
    function withdraw_all() public {

        require((msg.sender == owner) || (msg.sender == benAddress));
        if ((msg.sender == owner) && (balanceOf[owner] > 0)){
            owner.transfer(this.balance);
        }else if((msg.sender == benAddress) && (balanceOf[benAddress] > 0)){
            benAddress.transfer(this.balance);
        }
    }
    function getCollectedAmount() public returns (uint256){
        require((msg.sender==owner)||(msg.sender==benAddress));
        return amountCollected;
    }
    function freezeAccount(address target, bool freeze) onlyOwner public {
        frozenAccount[target] = freeze;
        FrozenFunds(target, freeze);
    }
    function allowTransferToken() public constant returns (uint256){
        return icoTokenPrice;
    }
    function transferOwnership(address newOwner) public onlyOwner {
        balanceOf[owner] = 0;
        balanceOf[newOwner] = remaining;
        owner = newOwner;
    }
}

// dropped 1 malformed fragment(s) from the model output
