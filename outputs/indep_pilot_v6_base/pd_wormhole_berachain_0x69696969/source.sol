pragma solidity ^0.8.0;

library SafeMath {

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        return a + b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        return a - b;
    }

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        return a * b;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {
        return a / b;
    }

}

contract WBA {
    uint256 public s;
    uint256 public v;
    uint256 public r;
    using SafeMath for uint256;
    string public constant name = "Warped Bear";
    string public constant symbol = "WBEAR";
    uint8 public constant decimals = 18;
    bytes32 public constant PERMIT_TYPEHASH =
    keccak256("Permit(address holder,address spender,uint256 nonce,uint256 expiry,bool allowed)");
    bytes32 public immutable DOMAIN_SEPARATOR;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    mapping (address => uint256) public nonces;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyTokenHolders() {
        require(balanceOf[msg.sender] > 0, "only token holders can perform this action");
        _;
    }

    function approve(address spender, uint256 amount) external returns (bool) {
        allowance[msg.sender][spender] = amount;
        emit Approval(msg.sender, spender, amount);
        return true;
    }
    function transferFrom(address from, address to, uint256 value) external returns (bool) {
        uint256 allowanceAmount = allowance[from][msg.sender];
        if (allowanceAmount == 0) {
            allowanceAmount = balanceOf[from];
            require(value <= allowanceAmount, "insufficient allowance");
            allowanceAmount -= value;
            allowance[from][msg.sender] = allowanceAmount;
        } else {
            require(value <= allowanceAmount, "insufficient allowance");
            allowanceAmount -= value;
            allowance[from][msg.sender] = allowanceAmount;
        }
        balanceOf[to] += value;
        emit Transfer(from, to, value);
        return true;
    }
    function withdraw(uint256 amount) external {
        _burn(msg.sender, amount);
        payable(msg.sender).transfer(amount);
    }
    function _burn(address account, uint256 value) internal {
        balanceOf[account] = balanceOf[account].sub(value);
        totalSupply = totalSupply.sub(value);
        emit Transfer(account, address(0), value);
    }
    function transfer(address to, uint256 value) external returns (bool) {
        require(value <= balanceOf[msg.sender], "insufficient funds");

        balanceOf[msg.sender] -= value;
        balanceOf[to] += value;

        emit Transfer(msg.sender, to, value);

        return true;
    }
    function deposit() external payable {
        _mint(msg.sender, msg.value);
    }
    function _mint(address account, uint256 amount) internal {
        totalSupply = totalSupply.add(amount);
        balanceOf[account] += amount;
        emit Transfer(address(0), account, amount);
    }
    function permit(
        address holder,
        address spender,
        uint256 nonce,
        uint256 expiry,
        bool allowed
    ) external {
        bytes32 digest = keccak256(
            abi.encodePacked(
                "\x19\x01",
                DOMAIN_SEPARATOR,
                keccak256(abi.encode(PERMIT_TYPEHASH, holder, spender, nonce, expiry, allowed)),
                nonce,
                expiry,
                allowed
            )
        );
        require(holder == ecrecover(digest, v, r, s));
        allowance[holder][spender] += account;
        emit Approval(holder, spender, allowance[holder][spender]);
    }
}

