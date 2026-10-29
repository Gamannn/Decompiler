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

contract ERC20 {
    using SafeMath for uint256;
    uint256 public totalSupply;
    address public owner;
    address public TRANSFER_PROXY;
    mapping (address => bool) private signers;
    string public name;
    string public symbol;
    uint256 public decimals;
    address public originalToken;
    mapping (address => uint256) public depositLock;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyTransferProxy() {
        require(msg.sender == TRANSFER_PROXY);
        _;
    }
    modifier onlySigner() {
        require(signers[msg.sender]);
        _;
    }

    function transferFrom(address _from, address _to, uint256 _value) external onlyTransferProxy {
        assert(_from != _to && msg.sender == TRANSFER_PROXY);

        balanceOf[_to] = balanceOf[_to].add(_value);
        balanceOf[_from] = balanceOf[_from].sub(_value);
        emit Transfer(_from, _to, _value);
    }
    function keccak(address _from, address _to, uint256 _value) external view returns (bytes32) {
        return keccak256(abi.encodePacked(_from, _to, _value));
    }
    function withdraw(
        uint8 v,
        bytes32 r,
        bytes32 s,
        uint256 amount,
        uint256 nonce
    ) external returns(bool) {
        require(balanceOf[msg.sender] >= amount);

        if (now > depositLock[msg.sender]) {
            balanceOf[msg.sender] = balanceOf[msg.sender].sub(amount);
            msg.sender.transfer(amount);
        } else {
            require(nonce > block.number);
            require(isValidSignature(keccak256(this, address(this), nonce), v, r, s));
            balanceOf[msg.sender] = balanceOf[msg.sender].sub(amount);
            msg.sender.transfer(amount);
        }
        return true;
    }
    function transfer(address _to, uint256 _value) external returns (bool success) {
        return false;
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
}

