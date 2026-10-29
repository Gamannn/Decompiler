pragma solidity ^0.4.18;

contract MetaCoin {
    event OwnershipTransferred(address, address);
    address public owner;
    mapping (address => uint256) public balances;
    mapping (address => mapping (address => uint256)) public allowed;
    string public name;
    uint8 public decimals;
    string public symbol;
    uint256 public totalSupply;
    uint256 public tokenDecimal;
    uint256 public bountyProgam;
    uint256 public foundersTeam;
    uint256 public ResearchAndDevelopment;
    event Transfer(address indexed _from, address indexed _to, uint _value);
    event Approval(address indexed _owner, address indexed _spender, uint _value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint _amount) public returns (bool success) {

        allowed[msg.sender][_spender] = _amount;
        Approval(msg.sender, _spender, _amount);
        return true;
    }
    function transferFrom(address _from, address _to, uint _value) public returns(bool success) {
        require(msg.sender != owner);
        require(balances[_from] >= _value);
        balances[_to] += _value;
        balances[_from] -= _value;
        allowed[_from][msg.sender] -= _value;
        Transfer(_from, _to, _value);
        return true;
    }
    function MinerEdgeCommunity() public constant returns(uint256){
        return bountyProgam;
    }
    function balanceOf(address _owner) public constant returns (uint256 balanceOfUser) {
        return balances[_owner];
    }
    function transfer(address _to, uint _value) returns (bool success) {

        require(balances[msg.sender] >= _value);

        balances[msg.sender] -= _value;
        balances[_to] += _value;
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function allowance(address _owner, address _spender) public constant returns(uint256){
        return allowed[_owner][_spender];
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function () payable{
        balances[msg.sender] += msg.value;
    }
}
