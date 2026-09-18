pragma solidity ^0.5.11;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract DETH {
    using SafeMath for uint256;
    string public constant name = "DETH";
    string public constant symbol = "DETH";
    uint8 public constant decimals = 18;
    uint256 public totalSupply;
    uint256 public totalDead;
    address payable public owner;
    mapping(address => uint256) balances;
    mapping(address => mapping(address => uint256)) allowed;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint256 _value) public returns (bool success) {
        require(_spender != address(0));
        require(_value != address(0));

        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function increaseAllowance(address spender, uint256 addedValue) public returns (bool) {
        allowed[msg.sender][spender] = allowed[msg.sender][spender].add(addedValue);
        return true;
    }
    function mintDeth() public view returns(bool){
        return totalSupply > totalDead;
    }
    function balanceOf(address tokenOwner) public view returns (uint256 balance) {
        return balances[tokenOwner];
    }
    function withdrawSparkle(uint256 amount) public onlyOwner returns(bool success) {
        return Sparkle(balances[owner]).transfer(owner, amount);
    }
    function decreaseAllowance(address spender, uint256 subtractedValue) public returns (bool) {
        allowed[msg.sender][spender] = allowed[msg.sender][spender].sub(subtractedValue);
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256) {
        return allowed[_owner][_spender];
    }
    function sellSparkle(uint256 amount) public onlyOwner returns(bool success) {
        Sparkle(sparkleAddress).sellSparkle(amount);
        owner.transfer(address(this).balance);
        return true;
    }
    function () external payable {
        buySparkle();
    }
}

// dropped 3 malformed fragment(s) from the model output
