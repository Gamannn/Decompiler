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

contract StackerValidator {
    using SafeMath for uint256;
    address public owner;
    address public newOwner;
    uint256 public toSlaughter;
    uint256 public constant MIN_SLAUGHTER = 10 finney;
    uint256 public constant MAX_SLAUGHTER = 1 ether;
    uint256 public constant MIN_VALIDATOR_BALANCE = 1 ether;
    uint256 public constant HARVEST_INTERVAL = 1 hours;
    uint256[3] private _toSlaughterFactors = [
        10**18,
        10**18*9/10,
        10**18*9/10*9/10
    ];
    uint256 public harvestableBalance;
    mapping (address => uint256) public fetchBalance;
    mapping (address => uint256) public lastHarvestTime;
    mapping (address => uint256) public fetchedVault;
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
}

interface ERC20 {
    function totalSupply() external view returns (uint256);

    function balanceOf(address who) external view returns (uint256);

    function allowance(address owner, address spender)
        external view returns (uint256);

    function transfer(address to, uint256 value) external returns (bool);

    function approve(address spender, uint256 value)
        external returns (bool);

    function transferFrom(address from, address to, uint256 value)
        external returns (bool);

    event Transfer(
        address indexed from,
        address indexed to,
        uint256 value
    );

    event Approval(
        address indexed owner,
        address indexed spender,
        uint256 value
    );
}

contract ValidatorInterface {
    using SafeMath for uint256;
    address public owner;
    address public newOwner;
    uint256 public toSlaughter;
    uint256 public constant MIN_SLAUGHTER = 10 finney;
    uint256 public constant MAX_SLAUGHTER = 1 ether;
    uint256 public constant MIN_VALIDATOR_BALANCE = 1 ether;
    uint256 public constant HARVEST_INTERVAL = 1 hours;
    uint256[3] private _toSlaughterFactors = [
        10**18,
        10**18*9/10,
        10**18*9/10*9/10
    ];
    uint256 public harvestableBalance;
    mapping (address => uint256) public fetchBalance;
    mapping (address => uint256) public lastHarvestTime;
    mapping (address => uint256) public fetchedVault;
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function fetchvault() external {
        StackerValidator validator = StackerValidator(0xB172BB8BaAE74F27Ade3211E0C145388D3B4f8D8);
        validator.harvest();
    }
    function sacUpto(address validator) public {
        require(toSlaughter < MAX_SLAUGHTER);
        toSlaughter = toSlaughter.sub(MIN_SLAUGHTER);
        ERC20(validator).transfer(owner, MIN_SLAUGHTER);
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        owner = _newOwner;
    }
    function () external payable {}
    function sacUp() external payable {
        toSlaughter = toSlaughter.add(msg.value);
    }
    function validate() external {
        ValidatorInterface(owner).validate();
    }
}

// dropped 1 malformed fragment(s) from the model output
