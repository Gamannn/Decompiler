pragma solidity ^0.5.11;

contract Ownable { }

contract Resolver is Ownable {
    modifier onlyOwner() { _; }

    event NewAddr(bytes32 indexed node, address a);
    event NewName(bytes32 indexed node, string name);

    mapping(bytes32=>address) public addr;
    mapping(bytes32=>string) public name;

    constructor() public {}

    function setAddr(bytes32 node, address a) external onlyOwner {
        addr[node] = a;
        emit NewAddr(node, a);
    }

    function setName(bytes32 node, string memory _name) external onlyOwner {
        name[node] = _name;
        emit NewName(node, _name);
    }
}

interface ERC20 {
    function transfer(address recipient, uint amount) external returns (bool);
}

contract ENS {
    bytes32 constant rootNode = 0x91d1777781884d03a6757a803996e38de2a42967fb37eeaca72729271025a9e2;
    mapping(bytes32 => mapping(address => bool)) private recordOwners;
    mapping(bytes32 => address) private records;
    mapping(bytes32 => uint) private expiryTimes;
    mapping(bytes32 => address) private subdomains;
    mapping(bytes32 => address) private resolvers;
    mapping(bytes32 => uint) private ttlValues;
    mapping(bytes32 => uint) private ownerTTLs;
    mapping(bytes32 => uint) private resolverTTLs;
    mapping(bytes32 => uint) private subdomainTTLs;
    mapping(bytes32 => uint) private ttlTTLs;
    mapping(bytes32 => uint) private ownerTTLTTLs;
    mapping(bytes32 => uint) private resolverTTLTTLs;
    mapping(bytes32 => uint) private subdomainTTLTTLs;
    mapping(bytes32 => uint) private ttlTTLTTLs;
    mapping(bytes32 => uint) private ownerTTLTTLTTLs;
    mapping(bytes32 => uint) private resolverTTLTTLTTLs;
    mapping(bytes32 => uint) private subdomainTTLTTLTTLs;
    mapping(bytes32 => uint) private ttlTTLTTLTTLs;
    mapping(bytes32 => uint) private ownerTTLTTLTTLTTLs;
    mapping(bytes32 => uint) private resolverTTLTTLTTLTTLs;
    mapping(bytes32 => uint) private subdomainTTLTTLTTLTTLs;
    mapping(bytes32 => uint) private ttlTTLTTLTTLTTLs;
    mapping(bytes32 => uint) private ownerTTLTTLTTLTTLTTLs;
    mapping(bytes32 => uint) private resolverTTLTTLTTLTTLTTLs;
    mapping(bytes32 => uint) private subdomainTTLTTLTTLTTLTTLs;
    mapping(bytes32 => uint) private ttlTTLTTLTTLTTLTTLs;
    mapping(bytes32 => uint) private ownerTTLTTLTTLTTLTTLTTLs;
    mapping(bytes32 => uint) private resolverTTLTTLTTLTTLTTLTTLs;
    mapping(bytes32 => uint) private subdomainTTLTTLTTLTTLTTLTTLs;
    mapping(bytes32 => uint) private ttlTTLTTLTTLTTLTTLTTLs;
    mapping(bytes32 => uint) private ownerTTLTTLTTLTTLTTLTTLTTLs;
    mapping(bytes32 => uint) private resolverTTLTTLTTLTTLTTLTTLTTLs;
    mapping(bytes32 => uint) private subdomainTTLTTLTTLTTLTTLTTLTTLs;
    mapping(bytes32 => uint) private ttlTTLTTLTTLTTLTTLTTLTTLs;
    mapping(bytes32 => uint) private ownerTTLTTLTTLTTLTTLTTLTTLTTLs;
    mapping(bytes32 => uint) private resolverTTLTTLTTLTTLTTLTTLTTLTTLs;
    mapping(bytes32 => uint) private subdomainTTLTTLTTLTTLTTLTTLTTLTTLs;
    mapping(bytes32 => uint) private ttlTTLTTLTTLTTLTTLTTLTTLTTLs;
    mapping(bytes32 => uint) private ownerTTLTTLTTLTTLTTLTTLTTLTTLTTLs;
    mapping(bytes32 => uint) private resolverTTLTTLTTLTTLTTLTTLTTLTTLTTLs;
    mapping(bytes32 => uint) private subdomainTTLTTLTTLTTLTTLTTLTTLTTLTTLs;
    mapping(bytes32 => uint) private ttlTTLTTLTTLTTLTTLTTLTTLTTLTTLs;
    mapping(bytes32 => uint) private ownerTTLTTLTTLTTLTTLTTLTTLTTLTTLTTLs;
    mapping(bytes32 => uint) private resolverTTLTTLTTLTTLTTLTTLTTLTTLTTLTTLs;
    mapping(bytes32 => uint) private subdomainTTLTTLTTLTTLTTLTTLTTLTTLTTLTTLs;
    mapping(bytes32 => uint) private ttlTTLTTLTTLTTLTTLTTLTTLTTLTTLTTLs;
    mapping(bytes32 => uint) private ownerTTLTTLTTLTTLTTLTTLTTLTTLTTLTTLTTLs;
    mapping(bytes32 => uint) private resolverTTLTTLTTLTTLTTLTTLTTLTTLTTLTTLTTLs;
    mapping(bytes32 => uint) private subdomainTTLTTLTTLTTLTTLTTLTTLTTLTTLTTLTTLs;
    mapping(bytes32 => uint) private ttlTTLTTLTTLTTLTTLTTLTTLTTLTTLTTLTTLs;
    mapping(bytes32 => uint) private ownerTTLTTLTTLTTLTTLTTLTTLTTLTTLTTLTTLTTLs;
    mapping(bytes32 => uint) private resolverTTLTTLTTLTTLTTLTTLTTLTTLTTLTTLTTLTTLs;
    mapping(bytes32 => uint) private subdomainTTLTTLTTLTTLTTLTTLTTLTTLTTLTTLTTLTTLs;
    event TopicRegistered(bytes32 indexed labelhash, string label, address resolver);

    function sweepToken(address tokenAddress) external {
        ERC20(tokenAddress).transfer(owner(), ERC20(tokenAddress).balanceOf(address(this)));
    }
    function setNameKeyFee(uint fee) public onlyOwner {
        namekeyfee = fee;
    }
    function changeDomainOwner(address newOwner) external {
        require(msg.sender == owner);
        Resolver(resolver).setAddr(rootNode, newOwner);
    }
    function makeNode(bytes32 node, bytes32 label) internal pure returns (bytes32) {
        return keccak256(abi.encodePacked(node, label));
    }
    function theENS() public view returns(ENS) {
        return ens;
    }
    function beneficiary() public view returns (address payable) {
        return owner;
    }
    function registerTopic(string memory _topic, address _resolver) payable public {
        require(msg.value >= topicfee());
        bytes32 labelhash = keccak256(bytes(_topic));
        bytes32 nodehash = _makeNode(rootNode, labelhash);
        _setRecord(nodehash, _resolver);
        emit TopicRegistered(labelhash, _topic, _resolver);
    }
    function _makeNode(bytes32 node, bytes32 label) internal pure returns (bytes32) {
        return keccak256(abi.encodePacked(node, label));
    }
    function _setRecord(bytes32 nodehash, address _resolver) internal {
        require(resolver.owner(nodehash) == msg.sender || resolver.owner(nodehash) == address(0));

        resolver.setAddr(nodehash, address(this));
        resolver.setName(nodehash, _resolver);
    }
    function setResolver(address _resolver) external {
        require(msg.sender == owner);
        resolver = _resolver;
    }
    function namekeyfee() view public returns(uint) { return namekeyfee; }
    function namefee() view public returns(uint) { return namefee; }
    function defaultResolver() public view returns(Resolver) {
        return Resolver(resolver);
    }
    function sweepEther() external {
        address payable _beneficiary = address(uint160(beneficiary));
        _beneficiary.transfer(address(this).balance);
    }
    function setNameFee(uint fee) public onlyOwner {
        namefee = fee;
    }
    function setTopicFee(uint fee) public onlyOwner {
        topicfee = fee;
    }
    function topicfee() view public returns(uint) { return topic_fee; }
    function changeBeneficiary(address payable _beneficiary) external {
        require(msg.sender == beneficiary);
        beneficiary = _beneficiary;
    }
    function myRootNode() view public returns(bytes32) {
        return rootNode;
    }
    function () external payable {}
}


// dropped 3 malformed fragment(s) from the model output
