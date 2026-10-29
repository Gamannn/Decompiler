pragma solidity ^0.4.11;

contract tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData); }

contract Token {
    string public standard = 'Token 0.1';
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    address public getOwner;
    bool public isLocked = true;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner(){
        require(isOwner[msg.sender]);
        _;
    }
    modifier notLocked(){
        require(!isLocked);
        _;
    }

    function approve(address _spender, uint256 _value)
        returns (bool success) {
        return super.approve(_spender, _value);
    }
    function transferFrom(address _from, address _to, uint256 _value) notLocked returns (bool success){
        return super.transferFrom(_from, _to, _value);
    }
    function isOwner(address _addr) constant returns(bool){
        return (_addr == getOwner);
    }
    function issue(address _to, uint256 _value) onlyOwner returns (bool success){
        if(msg.data.length != 4 + 2*32) throw;
        if(balanceOf[_to] + _value < balanceOf[_to]) throw;
        balanceOf[_to] += _value;
        totalSupply += _value;
        Transfer(0, this, _value);
        Transfer(this, _to, _value);
        return true;
    }
    function retreiveTokens(address _tokenAddr) onlyOwner{
        tokenRecipient token = tokenRecipient(_tokenAddr);
        uint256 amount = token.balanceOf(address(this));
        if(amount > 0){
            token.transfer(getOwner, amount);
        }
    }
    function unlock() onlyOwner returns(bool success){
        isLocked = false;
        return !isLocked;
    }
    function transfer(address _to, uint256 _value) notLocked returns (bool success) {
        return super.transfer(_to, _value);
    }
    function transferOwnership(address newOwner) onlyOwner{
        getOwner = newOwner;
    }
}

