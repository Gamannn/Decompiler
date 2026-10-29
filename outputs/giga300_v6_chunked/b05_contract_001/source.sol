pragma solidity ^0.5.11;

interface ERC20 {
    function transfer(address recipient, uint amount) external returns (bool);
}

contract Resolver {
    event NewAddr(bytes32 indexed node, address a);
    event NewName(bytes32 indexed node, string name);
    mapping(bytes32=>address) public addr;
    mapping(bytes32=>string) public name;
    event TopicRegistered(bytes32 indexed labelhash, string label, address resolver);

    constructor() public {}
    function setAddr(bytes32 node, address a) external onlyOwner {
        addr[node] = a;
        emit NewAddr(node, a);
    }
    function setName(bytes32 node, string memory _name) external onlyOwner {
        name[node] = _name;
        emit NewName(node, _name);
    }
    function sweepToken(address tokenAddress) external {
        ERC20(tokenAddress).transfer(owner(), ERC20(tokenAddress).balanceOf(address(this)));
    }
    function setNameKeyFee(uint fee) public {
        require(msg.sender == owner);
        namekeyfee = fee;
    }
    function changeDomainOwner(address newowner) public {
        require(msg.sender == owner);
        theENS().setRecord(rootNode, newowner);
    }
    function makeNode(bytes32 node, bytes32 label) internal pure returns (bytes32) {
        return keccak256(abi.encodePacked(node, label));
    }
    function theENS() public view returns(ENS) {
        return ens;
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
    function setResolver(Resolver _resolver) external {
        require(msg.sender == owner);
        resolver = _resolver;
    }
    function sweepEther() external {
        address payable _beneficiary = beneficiary();
        _beneficiary.transfer(address(this).balance);
    }
    function changeBeneficiary(address _beneficiary) external {
        require(msg.sender == beneficiary);
        beneficiary = _beneficiary;
    }
}


// dropped 3 malformed fragment(s) from the model output
