pragma solidity ^0.5.16;

contract NanoDGD {
    uint256 public weiPerNanoDGD;
    bool public isInitialized;
    DGD private dgdTokenContract;
    address payable public owner;
    event Initialized(uint256 weiPerNanoDGD);
    event Burn(address burner, uint256 nanoDGBurned, uint256 weiBurned);
    modifier onlyDGDContract() {
        require(msg.sender == address(dgdTokenContract));
        _;
    }
}

contract DGD {
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    address private _owner;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner() {
        require(msg.sender == _owner);
        _;
    }

    function init(uint256 _weiPerNanoDGD, address _dgdAddress) external returns(bool success) {
        require(msg.sender == owner);

        require(!isInitialized, "contract is already initialized");

        require(_weiPerNanoDGD > 0, "rate cannot be zero");

        require(_dgdAddress != address(0x0), "address cannot be empty");
        DGD candidateContract = DGD(_dgdAddress);
        require(candidateContract.name() != "", "address does not contain a DGD token");

        weiPerNanoDGD = _weiPerNanoDGD;
        dgdTokenContract = candidateContract;
        isInitialized = true;
        return true;
    }
    function () external payable {}
    function dgdTokenContract() external view returns (DGD) {
        return dgdTokenContract;
    }
}

// dropped 1 malformed fragment(s) from the model output
