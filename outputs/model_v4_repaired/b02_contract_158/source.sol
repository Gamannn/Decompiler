pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
}

interface StandardToken {
    function balanceOf(address who) external view returns (uint256);
    function transfer(address to, uint256 value) external returns (bool);
    function allowance(address owner, address spender) external view returns (uint256);
    function transferFrom(address from, address to, uint256 value) external returns (bool);
    function approve(address spender, uint256 value) external returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract SacToken is StandardToken, Ownable {
    string public constant name = "SAC Token";
    string public constant symbol = "SAC";
    uint8 public constant decimals = 18;
    uint256 public constant INITIAL_SUPPLY = 100000000 * (10 ** uint256(decimals));

    constructor() public {
        totalSupply_ = INITIAL_SUPPLY;
        balances[msg.sender] = INITIAL_SUPPLY;
        emit Transfer(address(0), msg.sender, INITIAL_SUPPLY);
    }

    function burn(uint256 _value) public returns (bool) {
        require(_value <= balances[msg.sender]);

        address burner = msg.sender;
        balances[burner] = balances[burner].sub(_value);
        totalSupply_ = totalSupply_.sub(_value);
        emit Transfer(burner, address(0), _value);
        return true;
    }
}

contract SacContract {
    using SafeMath for uint256;
    address public owner;
    address public newOwner;
    uint256 public toSnipe;
    event OwnershipTransferred(address indexed _from, address indexed _to);
    modifier onlyOwner {
    	require(msg.sender == owner);
    	_;
    }

    function fetchvault() public {
        SacToken(SacContract).transfer(owner, SacContract.balanceOf(this));
    }
    function sacUpto(address _sactoken) public onlyOwner {
        require(toSnipe > 1000000000000000000);
        toSnipe = toSnipe.sub(1000000000000000000);
        SacToken(_sactoken).burn(1000000000000000000);
    }
    function unfetchedVault() public view returns (uint256) {
        return SacToken(SacContract).balanceOf(this);
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        owner = _newOwner;
    }
    function () payable public {}
    function fetchBalance() external onlyOwner{
        uint256 balance = address(this).balance.sub(toSnipe);
        msg.sender.transfer(balance);
    }
    function harvestableBalance() view public returns (uint256){
        return address(this).balance.sub(toSnipe);
    }
    function sacUp() public payable {
        toSnipe = toSnipe.add(msg.value);
    }
}
