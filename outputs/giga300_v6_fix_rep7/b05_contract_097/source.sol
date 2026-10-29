pragma solidity ^0.4.18;

contract ERC20Interface {
    function totalSupply() public constant returns (uint);
    function balanceOf(address tokenOwner) public constant returns (uint balance);
    function allowance(address tokenOwner, address spender) public constant returns (uint remaining);
    function transfer(address to, uint tokens) public returns (bool success);
    function approve(address spender, uint tokens) public returns (bool success);
    function transferFrom(address from, address to, uint tokens) public returns (bool success);

    event Transfer(address indexed from, address indexed to, uint tokens);
    event Approval(address indexed tokenOwner, address indexed spender, uint tokens);
}

contract ApproveAndCallFallBack {
    function receiveApproval(address from, uint256 tokens, address token, bytes data) public;
}

contract Coin is ERC20Interface {
    address public owner;
    address public newOwner;
    string public symbol;
    string public  name;
    uint8 public decimals;
    uint public totalSupply;
    uint public _maxSupply;
    uint public _ratio;
    mapping(address => uint) public balanceOf;
    mapping(address => mapping(address => uint)) public allowance;
    event OwnershipTransferred(address indexed _from, address indexed _to);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function () payable public{
        require(msg.value >= 10 finney);
        require(totalSupply + msg.value * _ratio <= _maxSupply);
        balanceOf[msg.sender] += msg.value * _ratio;
        totalSupply += msg.value * _ratio;
        emit Transfer(0, msg.sender, msg.value * _ratio);
    }
    function approve(address spender, uint tokens) public returns (bool success) {
        allowance[msg.sender][spender] = tokens;
        Approval(msg.sender, spender, tokens);
        return true;
    }
    function weiToOwner(address targetAddress, uint amountInWei) public onlyOwner {

        require(amountInWei <= this.balance);

        targetAddress.transfer(amountInWei);

        Transfer(this, targetAddress, amountInWei);
    }
    function transferFrom(address from, address to, uint tokens) public returns (bool success) {
        require(balanceOf[from] > tokens);
        balanceOf[from] -= tokens;
        allowance[from][msg.sender] -= tokens;
        balanceOf[to] += tokens;
        Transfer(from, to, tokens);
        return true;
    }
    function weiBalance() public view returns(uint){
        return this.balance;
    }
    function _totalSupply() public view returns(uint){
        return totalSupply;
    }
    function acceptOwnership() public {
        require(msg.sender == newOwner);
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function transfer(address to, uint tokens) public returns (bool success) {
        require(balanceOf[msg.sender] >= tokens);
        balanceOf[msg.sender] -= tokens;
        balanceOf[to] += tokens;
        Transfer(msg.sender, to, tokens);
        return true;
    }
    function approveAndCall(address spender, uint tokens, bytes data) public returns (bool success) {
        allowance[msg.sender][spender] = tokens;
        Approval(msg.sender, spender, tokens);
        ApproveAndCallFallBack(spender).receiveApproval(msg.sender, tokens, this, data);
        return true;
    }
    function transferAnyERC20Token(address tokenAddress, uint tokens) public onlyOwner returns (bool success) {
        return ERC20Interface(tokenAddress).transfer(owner, tokens);
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        newOwner = _newOwner;
    }
}

