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

    function mod(uint256 a, uint256 b) internal pure returns (uint256) {

        return a % b;
    }
}

contract Wperead {
    using SafeMath for uint256;
    string public constant name = "Wappeded Beer";
    string public constant symbol = "WBERA";
    uint8 public constant decimals = 18;
    bytes32 public constant DOMAIN_SEPARATOR = keccak256(
        abi.encode(
            keccak256("EIP712Domain(string name,string version,uint256 chainId,address verifyingContract)"),
            keccak256(bytes(name)),
            keccak256(bytes("1")),
            block.chainid,
            address(this)
        )
    );
    uint256 public totalSupply;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    mapping(address => uint256) public nonces;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event Deposit(address indexed dst, uint256 amount);
    event Withdrawal(address indexed src, uint256 amount);

    function approve(address spender, uint256 value) external returns (bool) {
        allowance[msg.sender][spender] = value;
        emit Approval(msg.sender, spender, value);
        return true;
    }
    function transferFrom(address src, address dst, uint256 wad) external returns (bool) {
        require(balanceOf[src] >= wad, "insufficient funds");
        balanceOf[src] -= wad;
        require(allowance[src][dst] >= wad, "insufficient allowance");
        allowance[src][dst] -= wad;
        balanceOf[dst] += wad;
        emit Transfer(src, dst, wad);
        return true;
    }
    function withdraw(uint256 wad) external {
        _withdraw(msg.sender, wad);
    }
    function _withdraw(address dst, uint256 wad) internal {
        require(balanceOf[dst] >= wad, "insufficient funds");
        balanceOf[dst] -= wad;
        totalSupply -= wad;
        emit Transfer(dst, address(0), wad);
        payable(dst).transfer(wad);
    }
    function transfer(address to, uint256 value) external returns (bool);
    function deposit() payable external {
        _deposit(msg.sender, msg.value);
    }
    function _deposit(address sender, uint256 amount) private {
        totalSupply += amount;
        balanceOf[sender] += amount;
        emit Deposit(sender, amount);
    }
    function permit(
        address owner,
        address spender,
        uint256 value,
        uint256 deadline,
        uint8 v,
        bytes32 r,
        bytes32 s
    ) external override {

        require(deadline >= block.timestamp, "Wrapped Beer");
        bytes32 digest = keccak256(
            abi.encodePacked(
                "\x19\x01",
                DOMAIN_SEPARATOR,
                keccak256(abi.encode(owner, spender, value, nonces[owner]++, deadline))
            )
        );

        address recoveredAddress = ecrecover(digest, v, r, s);

        require(recoveredAddress != address(0));
        require(recoveredAddress == owner);

        allowance[owner][spender] += value;
        emit Approval(owner, spender, value);
    }
}

