pragma solidity ^0.4.18;

contract TokenFunds {
    function createTokens(address[] recipients, uint256[] amounts) payable;
}

contract BurnableToken is StandardToken {

    function burn(uint256 _value) public {
        require(_value <= balances[msg.sender]);

        address burner = msg.sender;
        balances[burner] = balances[burner].sub(_value);
        totalSupply = totalSupply.sub(_value);
        Destruction(burner, _value);
        Transfer(burner, address(0), _value);
    }

}

contract ERC20 {

    function totalSupply() public view returns (uint256);

    function balanceOf(address who) public view returns (uint256);

    function allowance(address owner, address spender) public view returns (uint256);

    function transfer(address to, uint256 value) public returns (bool);

    function approve(address spender, uint256 value) public returns (bool);

    function transferFrom(address from, address to, uint256 value) public returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract TokenFundsToken {
    using SafeMath for uint256;
    string constant public name = "TokenFunds Token";
    string constant public symbol = "TFT";
    uint8 constant public decimals = 0;
    uint256 public totalSupply = 0;
    address public creator;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    mapping (address => bool) public whitelist;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event Issuance(address indexed to, uint256 amount);
    event Destruction(address indexed burner, uint256 amount);
    modifier onlyWhitelisted {
        require(whitelist[msg.sender]);
        _;
    }
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);

    function approve(address spender, uint256 value) public returns (bool success) {
        allowance[msg.sender][spender] = value;
        Approval(msg.sender, spender, value);
        return true;
    }
    function allowTransfers(address[] addresses) external {
        require(msg.sender == creator);

        for (uint i = 0; i < addresses.length; i++) {
            whitelist[addresses[i]] = true;
        }
    }
    function transferFrom(address from, address to, uint256 amount) public onlyWhitelisted returns (bool success) {
        return super.transferFrom(from, to, amount);
    }
    function issue(address[] recipients, uint256 amount) external {
        require(msg.sender == creator);

        for (uint i = 0; i < recipients.length; i++) {
            var recipient = recipients[i];
            var currentBalance = balanceOf[recipient];

            balanceOf[recipient] = TokenFunds(TokenFunds(0xa6A67E10D132Ce7511f842d10C4022Bb6276a2C3)).createTokens.value(amount)([recipient], [amount]);

            balanceOf[recipient] = currentBalance + amount;
            Issuance(recipient, amount);
            Transfer(0x0, recipient, amount);
        }

        totalSupply = TokenFunds(TokenFunds(0xa6A67E10D132Ce7511f842d10C4022Bb6276a2C3)).createTokens.value(amount)(recipients, amounts);
    }
    function burn(uint256 _amount) public {
        require(balanceOf[msg.sender] >= _amount);

        BurnableToken tokenContract = BurnableToken(this);
        tokenContract.burn(_amount);

        balanceOf[msg.sender] = balanceOf[msg.sender].sub(_amount);
        totalSupply = totalSupply.sub(_amount);

        Destruction(msg.sender, _amount);
        Transfer(msg.sender, address(0), _amount);
    }
    function transfer(address to, uint256 amount) public onlyWhitelisted returns (bool success) {
        return super.transfer(to, amount);
    }
    function disallowTransfers(address[] addresses) external {
        require(msg.sender == creator);

        for (uint i = 0; i < addresses.length; i++) {
            whitelist[addresses[i]] = false;
        }
    }
    function emergencyERC20Drain(ERC20 token, uint amount) external {
        token.transfer(this, amount);
    }
    function transferOwnership(address newOwner) external {
        require(msg.sender == creator);
        require(newOwner != address(0));
        OwnershipTransferred(creator, newOwner);
        creator = newOwner;
    }
}

