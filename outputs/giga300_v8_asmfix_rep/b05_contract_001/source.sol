pragma solidity ^0.5.1;

contract Ownable { }

contract Resolver is Ownable {
    modifier onlyOwner() { _; }

    event NewAddr(bytes32 indexed node, address a);
    event NewContenthash(bytes32 indexed node, bytes contenthash);

    mapping(bytes32=>address) public addr;
    mapping(bytes32=>bytes) public contenthash;

    constructor() public {}

    function setAddr(bytes32 node, address _addr) external onlyOwner {
        addr[node] = _addr;
        emit NewAddr(node, _addr);
    }

    function setContenthash(bytes32 node, bytes memory _contenthash) external onlyOwner {
        contenthash[node] = _contenthash;
        emit NewContenthash(node, _contenthash);
    }
}

library SafeERC20 {
    using SafeMath for uint256;
    using Address for address;

    function safeTransfer(IERC20 token, address to, uint256 value) internal {
        callOptionalReturn(token, abi.encodeWithSelector(token.transfer.selector, to, value));
    }

    function safeTransferFrom(IERC20 token, address from, address to, uint256 value) internal {
        callOptionalReturn(token, abi.encodeWithSelector(token.transferFrom.selector, from, to, value));
    }

    function safeApprove(IERC20 token, address spender, uint256 value) internal {

        require((value == 0) || (token.allowance(address(this), spender) == 0),
            "SafeERC20: approve from non-zero to non-zero allowance"
        );
        callOptionalReturn(token, abi.encodeWithSelector(token.approve.selector, spender, value));
    }

    function safeIncreaseAllowance(IERC20 token, address spender, uint256 value) internal {
        uint256 newAllowance = token.allowance(address(this), spender).add(value);
        callOptionalReturn(token, abi.encodeWithSelector(token.approve.selector, spender, newAllowance));
    }

    function safeDecreaseAllowance(IERC20 token, address spender, uint256 value) internal {
        uint256 newAllowance = token.allowance(address(this), spender).sub(value);
        callOptionalReturn(token, abi.encodeWithSelector(token.approve.selector, spender, newAllowance));
    }

    function callOptionalReturn(IERC20 token, bytes memory data) private {

        require(address(token).isContract(), "SafeERC20: call to non-contract");

        (bool success, bytes memory returndata) = address(token).call(data);
        require(success, "SafeERC20: low-level call failed");

        if (returndata.length > 0) {

            require(abi.decode(returndata, (bool)), "SafeERC20: ERC20 operation did not succeed");
        }
    }
}

library SafeMath {

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        require(c >= a, "SafeMath: addition overflow");

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b <= a, "SafeMath: subtraction overflow");
        uint256 c = a - b;

        return c;
    }

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {

        if (a == 0) {
            return 0;
        }

        uint256 c = a * b;
        require(c / a == b, "SafeMath: multiplication overflow");

        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        require(b > 0, "SafeMath: division by zero");
        uint256 c = a / b;

        return c;
    }

    function mod(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b != 0, "SafeMath: modulo by zero");
        return a % b;
    }
}

library Address {

    function isContract(address account) internal view returns (bool) {

        uint256 size;

        assembly { size := extcodesize(account) }
        return size > 0;
    }
}

interface IERC20 {

    function totalSupply() external view returns (uint256);

    function balanceOf(address account) external view returns (uint256);

    function transfer(address recipient, uint256 amount) external returns (bool);

    function allowance(address owner, address spender) external view returns (uint256);

    function approve(address spender, uint256 amount) external returns (bool);

    function transferFrom(address sender, address recipient, uint256 amount) external returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract NameRegistrar {
    ENS public theENS;
    Resolver public defaultResolver;
    bytes32 public myRootNode;
    address public beneficiary;
    uint public namefee;
    uint public namekeyfee;
    uint public topicfee;
    event SweepEtherEvent(address indexed receiver, uint amount);
    event SweepTokenEvent(address indexed tokenAddress, address indexed receiver, uint amount);
    event RegisterLabelEvent(string label, address indexed owner);
    event RegisterTopicEvent(string topic, address indexed owner);
    event ChangeBeneficiaryEvent(address indexed oldBeneficiary, address indexed newBeneficiary);
    event SetResolverEvent(address indexed resolver);
    event SetNameFeeEvent(uint fee);
    event SetNameKeyFeeEvent(uint fee);
    event SetTopicFeeEvent(uint fee);
}

contract ENS {
    mapping (bytes32=>mapping (address=>bool)) public authorisations;
    mapping (bytes32=>address) public owners;
    mapping (bytes32=>int16) public ttl;
    mapping (bytes32=>int16) public subnodeCount;
    mapping (bytes32=>uint64) public expiryTimes;
    bytes32 public rootNode;
    event AuthorisationChanged(bytes32 indexed node, address indexed owner, bool authorised);
    event NewOwner(bytes32 indexed node, bytes32 labelName, address owner);
    event Transfer(bytes32 indexed node, address owner);
    event ExpirySet(bytes32 indexed node, uint64 expiry);
    event NewTTL(bytes32 indexed node, uint64 ttl);
    event SubnodeCreated(bytes32 indexed node, bytes32 indexed label, address creator, address owner);
    modifier authorised(bytes32 node) {
        if (!(
            msg.sender == owners[node] || (
                authorisations[node][msg.sender] && owners[node] != address(0)
            )
        )) revert();
        _;
    }

    function sweepToken(address tokenAddress) external onlyBeneficiary {
        IERC20 token = IERC20(tokenAddress);
        uint balance = token.balanceOf(address(this));

        token.transfer(beneficiary, balance);
        emit SweepTokenEvent(tokenAddress, beneficiary, balance);
    }
    function setNameKeyFee(uint _namekeyfee) external onlyBeneficiary {
        namekeyfee = _namekeyfee;
        emit SetNameKeyFeeEvent(_namekeyfee);
    }
    function changeDomainOwner(address _newowner) public onlyBeneficiary {
        theENS.setSubnodeOwner(myRootNode, keccak256(abi.encodePacked("eth")), _newowner);
    }
    function registerLabelAndKey(string calldata label, bytes32 secret, bytes32 key, address owner) payable external {
        require(msg.value >= namekeyfee);
        bytes32 labelHash = keccak256(bytes(label));

        bytes32 node = makeNode(myRootNode, labelHash);
        address currentOwner = theENS.owners(node);
        if(currentOwner != address(0) && currentOwner != msg.sender) revert();

        theENS.setSubnodeOwner(myRootNode, labelHash, address(this));
        theENS.setOwner(node, owner);

        emit RegisterLabelEvent(label, owner);
    }
    function makeNode(bytes32 rootNode, bytes32 label) internal pure returns (bytes32) {
        return keccak256(abi.encodePacked(rootNode, label));
    }
    function registerTopic(string calldata topic, address owner) payable external {
        require(msg.value >= topicfee);
        bytes32 labelHash = makeHash(topic);
        theENS.setSubnodeOwner(myRootNode, labelHash, address(this));

        emit RegisterTopicEvent(topic, owner);
    }
    function makeHash(string memory _label) internal pure returns (bytes32 hash) {
        return keccak256(abi.encodePacked(_label));
    }
    function setResolver(Resolver _resolver) public onlyBeneficiary {
        defaultResolver = _resolver;
    }
    function sweepEther() public payable onlyBeneficiary {
        beneficiary.call.value(address(this).balance)();
    }
    function setNameFee(uint _namefee) public onlyBeneficiary {
        namefee = _namefee;
    }
    function setTopicFee(uint _topicfee) public onlyBeneficiary {
        topicfee = _topicfee;
    }
    function registerLabel(string calldata label, address owner) external payable {
        bytes32 labelHash = keccak256(bytes(label));

        require(msg.value >= namefee);

        bytes32 node = makeNode(myRootNode, labelHash);
        theENS.setSubnodeOwner(myRootNode, labelHash, address(this));

        theENS.setOwner(node, owner);
        theENS.setExpiryTime(node, uint64(now + 1 years));
        theENS.setTTL(node, 0);
        theENS.setAuthorisation(node, owner, true);

        emit RegisterLabelEvent(label, owner);
    }
    function changeBeneficiary(address _newBeneficiary) public onlyBeneficiary {
        beneficiary = _newBeneficiary;
        emit ChangeBeneficiaryEvent(beneficiary, _newBeneficiary);
    }
    function () external payable {}
}

