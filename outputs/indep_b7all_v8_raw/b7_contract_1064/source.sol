pragma solidity ^0.4.18;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

interface Burnable {
    function burnTokens(address holder, uint256 numTokens) external returns(bool success);
    function tokensToBurn() external view returns(uint256);
}

contract TokenFees {
    using SafeMath for uint256;
    string public constant name = "TokenFees Token";
    string public constant symbol = "TFT";
    uint8 public constant decimals = 0;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    uint256 public totalSupply = 0;
    address public creator;
    mapping(address => bool) public whitelist;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event Issuance(address indexed to, uint256 amount);
    event Destruction(address indexed burner, uint256 amount);
    modifier onlyWhitelisted() {
        require(whitelist[msg.sender]);
        _;
    }

    function approve(address spender, uint256 value) public returns (bool success) {
        allowance[msg.sender][spender] = value;
        Approval(msg.sender, spender, value);
        return true;
    }
    function allowTransfers(address[] addresses) external onlyOwner {
        for (uint i = 0; i < addresses.length; i++) {
            whitelist[addresses[i]] = true;
        }
    }
    function transferFrom(address from, address to, uint256 value) public onlyWhitelisted returns (bool success) {
        return super.transferFrom(from, to, value);
    }
    function issue(address[] recipients, uint256 amount) external onlyOwner {
        for (uint256 i = 0; i < recipients.length; i++) {
            balanceOf[recipients[i]] = SafeMath.add(balanceOf[recipients[i]], amount);
            Issuance(recipients[i], amount);
            Transfer(0x0, recipients[i], amount);
        }
        totalSupply = SafeMath.add(totalSupply, amount);
    }
    function burn(uint256 numTokens) public {
        address sender = msg.sender;
        require(numTokens <= balanceOf[sender]);

        balanceOf[sender] = Burnable(msg.sender).burnTokens(sender, numTokens);

        totalSupply = Burnable(msg.sender).tokensToBurn();

        Destruction(sender, numTokens);
        Transfer(sender, address(0), numTokens);
    }
    function transfer(address _to, uint256 _value) public onlyWhitelisted returns (bool success) {
        return super.transfer(_to, _value);
    }
    function disallowTransfers(address[] addresses) external onlyOwner {
        for (uint i = 0; i < addresses.length; ++i) {
            whitelist[addresses[i]] = false;
        }
    }
    function emergencyERC20Drain(ERC20 token, uint256 amount) external onlyWhitelisted {
        token.transfer(this, amount);
    }
    function transferOwnership(address newOwner) external onlyOwner {
        require(newOwner != address(0));
        OwnershipRenounced(msg.sender, newOwner);
        creator = newOwner;
    }
}

