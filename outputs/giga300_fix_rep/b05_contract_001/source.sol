pragma solidity ^0.5.0;

library SafeMath {

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        require(c >= a, "SafeMath: addition overflow");

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        return sub(a, b, "SafeMath: subtraction overflow");
    }

    function sub(uint256 a, uint256 b, string memory errorMessage) internal pure returns (uint256) {
        require(b <= a, errorMessage);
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
        return div(a, b, "SafeMath: division by zero");
    }

    function div(uint256 a, uint256 b, string memory errorMessage) internal pure returns (uint256) {

        require(b > 0, errorMessage);
        uint256 c = a / b;

        return c;
    }

    function mod(uint256 a, uint256 b) internal pure returns (uint256) {
        return mod(a, b, "SafeMath: modulo by zero");
    }

    function mod(uint256 a, uint256 b, string memory errorMessage) internal pure returns (uint256) {
        require(b != 0, errorMessage);
        return a % b;
    }
}

interface ERC20Interface {
    function transfer(address to, uint256 tokens) external returns (bool success);
}

contract Resolver {
    using SafeMath for uint256;
    address payable private _beneficiary;
    address private _defaultResolver;
    uint256 private _namefee;
    address private _changeDomainOwner;
    uint256 private _namekeyfee;
    uint256 private _topicfee;
    bytes32 private _myRootNode;
    event NameRegistered(bytes32 indexed labelhash, address indexed owner);
    event TopicRegistered(bytes32 indexed topichash, address indexed owner);
    event LabelKeyRegistered(bytes32 indexed labelhash, bytes32 indexed keyhash, bytes32 indexed valuehash);
    modifier onlyBeneficiary() {
        require(msg.sender == _beneficiary, "Only beneficiary can call this function.");
        _;
    }
    modifier onlyDefaultResolver() {
        require(msg.sender == _defaultResolver, "Only default resolver can call this function.");
        _;
    }
    modifier onlyChangeDomainOwner() {
        require(msg.sender == _changeDomainOwner, "Only change domain owner can call this function.");
        _;
    }

    function sweepToken(address tokenAddress) public onlyBeneficiary {
        ERC20Interface(tokenAddress).transfer(_beneficiary, ERC20Interface(tokenAddress).balanceOf(address(this)));
    }
    function setNameKeyFee(uint256 newfee) external onlyChangeDomainOwner {
        _namekeyfee = newfee;
    }
    function changeDomainOwner(address newowner) external onlyChangeDomainOwner {
        ENS(newowner).setSubnodeOwner(_myRootNode, "", msg.sender);
    }
    function registerLabelAndKey(
        string memory label,
        bytes32 keyhash,
        bytes32 valuehash,
        address owner
    ) public payable {
        require(msg.value >= _namekeyfee);

        bytes32 labelhash = keccak256(bytes(label));
        _registerLabel(labelhash, owner);
        _registerLabelKey(labelhash, keyhash, valuehash);
    }
    function _registerLabel(bytes32 labelhash, address owner) internal {
        require(ENS().recordExists(_myRootNode, labelhash));

        emit NameRegistered(labelhash, owner);
    }
    function _registerLabelKey(bytes32 labelhash, bytes32 keyhash, bytes32 valuehash) internal {
        bytes32 topichash = keccak256(abi.encodePacked(keyhash, labelhash));
        ENS().setSubnodeRecord(_myRootNode, labelhash, address(this), block.timestamp.add(31536000));
        Resolver(resolver()).setAddr(topichash, msg.sender);
        emit LabelKeyRegistered(labelhash, keyhash, valuehash);
    }
    function theENS() public view returns (address payable) {
        return _beneficiary;
    }
    function beneficiary() public view returns (address payable) {
        return _beneficiary;
    }
    function registerTopic(string memory topic, address owner) external payable {
        require(msg.value >= _topicfee, "Insufficient funds sent.");
        bytes32 topichash = keccak256(bytes(topic));
        _registerTopic(topichash, owner);
    }
    function _registerTopic(bytes32 topichash, address owner) internal {
        Registrar registrar = Registrar(_defaultResolver);
        require(registrar.ownerOf(topichash) == address(0x0), "Topic already registered.");

        registrar.mint(topichash, msg.sender);

        emit TopicRegistered(topichash, owner);
    }
    function setResolver(address newresolver) external onlyChangeDomainOwner {
        _defaultResolver = newresolver;
    }
    function namekeyfee() public view returns (uint256) {
        return _namekeyfee;
    }
    function namefee() public view returns (uint256) {
        return _namefee;
    }
    function defaultResolver() public view returns (address) {
        return _defaultResolver;
    }
    function sweepEther() external {
        _beneficiary.transfer(address(this).balance);
    }
    function setNameFee(uint256 newfee) external onlyBeneficiary {
        _namefee = newfee;
    }
    function setTopicFee(uint256 newfee) external onlyBeneficiary {
        _topicfee = newfee;
    }
    function topicfee() public view returns (uint256) {
        return _topicfee;
    }
    function registerLabel(string memory label, address owner) external payable {
        require(msg.value >= _namefee, "Insufficient funds sent.");
        bytes32 labelhash = keccak256(bytes(label));
        _registerLabel(labelhash, owner);
        emit NameRegistered(labelhash, owner);
    }
    function changeBeneficiary(address payable newBeneficiary) external onlyChangeDomainOwner {
        _beneficiary = newBeneficiary;
    }
    function myRootNode() public view returns (bytes32) {
        return _myRootNode;
    }
    function () external payable {}
}

