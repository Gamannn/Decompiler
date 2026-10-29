pragma solidity ^0.4.24;

interface ERC20Interface {;

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) external; }

contract EasyICO {
    event Approval(address indexed owner, address indexed spender, uint256 value);
    address public owner;
    address public newOwner;
    string public symbol;
    string public  name;
    uint8 public decimals;
    uint public totalSupply;
    uint public _maxSupply;
    uint public _ratio;
    mapping (address => uint) public balanceOf;
    mapping (address => mapping (address => uint)) public allowance;
    event Transfer(address indexed from, address indexed to, uint value);
    event OwnershipTransferred(address indexed _from, address indexed _to);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function () payable external{
       require(msg.value >= 1 finney);

       require(totalSupply + msg.value * _ratio <= _maxSupply);

       uint tokenAmount = msg.value * _ratio;
       balanceOf[msg.sender] += tokenAmount;
       totalSupply += tokenAmount;
       emit Transfer(0, msg.sender, tokenAmount);
    }
    function approve(address _spender, uint _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function weiToOwner(address receiver, uint amount) public onlyOwner {
    require(amount <= this.balance);
    receiver.transfer(amount);
    emit Transfer(receiver, amount);
    }
    function transferFrom(address _from, address _to, uint _value) public returns (bool success) {
        require(balanceOf[_from] > _value);
        balanceOf[_from] -= _value;
        allowance[_from][msg.sender] -= _value;
        balanceOf[_to] += _value;
        emit Transfer(_from, _to, _value);
        return true;
    }
    function weiBalance() public view returns(uint){
        return address(this).balance;
    }
    function _totalSupply() public view returns (uint) {
        return totalSupply;
    }
    function acceptOwnership() public {
        require(msg.sender == newOwner);
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function transfer(address _to, uint _value) public returns (bool success) {
        require(balanceOf[msg.sender] >= _value);

        balanceOf[msg.sender] -= _value;
        balanceOf[_to] += _value;
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function approveAndCall(address _spender, uint _value, bytes _extraData)
        public
        returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);

        tokenRecipient spender = tokenRecipient(_spender);
        spender.receiveApproval(msg.sender, _value, this, _extraData);
        return true;
    }
    function transferAnyERC20Token(address tokenAddress, uint tokens) public onlyOwner returns (bool success) {
        return ERC20Interface(tokenAddress).transfer(owner, tokens);
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        newOwner = _newOwner;
    }
}

