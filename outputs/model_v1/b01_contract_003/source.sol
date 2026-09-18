pragma solidity ^0.5.16;

contract NanoDGD {
    using SafeMath for uint256;
    uint256 public constant WEI_PER_NANO_DGD = 10**18;
    bool public isInitialized;
    address payable public owner;
    DGDToken public dgdTokenContract;
    event Initialized(address indexed _dgdTokenContract);
    event Burned(address indexed _burner, uint256 _nanoDGDAmount, uint256 _weiAmount);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier whenNotInitialized() {
        require(!isInitialized);
        _;
    }
    modifier whenInitialized() {
        require(isInitialized);
        _;
    }

    function weiPerNanoDGD() public view returns (uint256) {
        return WEI_PER_NANO_DGD;
    }
    function init(uint256 _nanoDGDAmount, address _dgdTokenContract) external onlyOwner whenNotInitialized returns(bool) {
        require(_nanoDGDAmount > 0);
        require(_dgdTokenContract != address(0));
        dgdTokenContract = DGDToken(_dgdTokenContract);
        isInitialized = true;
        return true;
    }
    function () external payable {}
}

// dropped 1 malformed fragment(s) from the model output
